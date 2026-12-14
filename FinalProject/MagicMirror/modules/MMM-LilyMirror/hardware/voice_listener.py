#!/usr/bin/env python3
"""Offline voice for MMM-LilyMirror: transcribes what you say to the mirror.

Two engines (both run in the Lab 3 venv, which has sherpa-onnx and faster-whisper):

  streaming (default)  sherpa-onnx streaming Zipformer (models/streaming-en-20M).
                       Turns speech into text *while you talk* and sends the
                       words as they come, so the mirror reacts ~0.2-0.5 s
                       after the last word instead of ~1.4 s.
  whisper              Silero VAD waits for the end of the sentence, then
                       faster-whisper tiny.en transcribes it (Lab 3's listen.py).

    "/home/pi/Interactive-Lab-Hub/Lab 3/.venv/bin/python" voice_listener.py --debug
    ... voice_listener.py --engine whisper --debug

JSON lines over stdin/stdout with node_helper.js:
    <- {"cmd":"listen","on":true}          (the sketch wants speech; false = idle)
    -> {"type":"transcript","text":"I am loved"}   (streaming: sent again as words are added)
    -> {"type":"status","message":"..."}

The p5 sketch decides whether a transcript matches the current affirmation.
"""

import argparse
import json
import os
import sys
import threading
import time
from pathlib import Path

SAMPLE_RATE = 16000
HERE = Path(__file__).resolve().parent
STREAM_MODEL = HERE / "models" / "streaming-en-20M"

state = {"listen": False, "changed": False}
args_ref = {"args": None}
lock = threading.Lock()
out_lock = threading.Lock()


def emit(obj):
    with out_lock:
        sys.stdout.write(json.dumps(obj) + "\n")
        sys.stdout.flush()


def status(msg):
    emit({"type": "status", "message": f"voice: {msg}"})


LOG = Path("/tmp/lily-voice.log")  # what was heard, for troubleshooting (tail -f it)


def debug(args, msg):
    if args.debug:
        print(msg, file=sys.stderr, flush=True)
    try:
        with LOG.open("a") as f:
            f.write(time.strftime("%H:%M:%S ") + msg + "\n")
    except OSError:
        pass


def read_commands():
    for line in sys.stdin:
        try:
            msg = json.loads(line)
        except ValueError:
            continue
        if msg.get("cmd") == "listen":
            with lock:
                state["listen"] = bool(msg.get("on"))
                state["changed"] = True
            try:
                with LOG.open("a") as f:
                    f.write(time.strftime("%H:%M:%S ") + f"mirror says listen={bool(msg.get('on'))}\n")
            except OSError:
                pass
    # mirror closed our stdin -> exit
    sys.exit(0)


def listening(args):
    """(listening now?, did it just change?)"""
    with lock:
        changed, state["changed"] = state["changed"], False
        return state["listen"] or args.debug, changed


def find_mic(name):
    import sounddevice as sd
    if name.isdigit():
        return int(name)
    for i, d in enumerate(sd.query_devices()):
        if d["max_input_channels"] > 0 and name.lower() in d["name"].lower():
            return i
    return None  # system default


def mic_chunks(sd, device, rate, seconds):
    """Yields mono float32 chunks from the mic. Audio is captured on PortAudio's
    own thread into a queue with a generous buffer, so slow decoding can never
    make the mic overflow (the camera's mic has a tiny 43 ms hardware buffer)."""
    import queue

    import numpy as np
    q = queue.Queue(maxsize=200)
    lost = {"n": 0, "t": 0.0}

    def callback(indata, frames, t, flags):
        if flags.input_overflow:
            lost["n"] += 1
        try:
            q.put_nowait(indata[:, 0].copy())
        except queue.Full:
            lost["n"] += 1

    want = int(seconds * rate)
    level = {"peak": 0.0, "t": time.time()}
    buf = np.empty(0, dtype=np.float32)
    with sd.InputStream(device=device, channels=1, dtype="float32", samplerate=rate,
                        blocksize=int(0.02 * rate), latency="high", callback=callback):
        while True:
            try:
                buf = np.concatenate([buf, q.get(timeout=3)])
            except queue.Empty:
                # no sound at all for 3 s: the mic was unplugged or the USB device
                # reset. Quit, and the mirror starts us again on the fresh device.
                status("mic stopped sending audio – restarting the voice listener")
                sys.stdout.flush()
                os._exit(3)
            while not q.empty() and len(buf) < want:
                buf = np.concatenate([buf, q.get_nowait()])
            if len(buf) >= want:
                level["peak"] = max(level["peak"], float(np.abs(buf).max()))
                if time.time() - level["t"] > 5:  # sound level, for troubleshooting
                    debug(args_ref["args"], f"mic peak level last 5 s: {level['peak']:.3f}")
                    level["peak"], level["t"] = 0.0, time.time()
                yield buf
                buf = np.empty(0, dtype=np.float32)
            if lost["n"] and time.time() - lost["t"] > 30:
                status(f"mic overflowed {lost['n']}x (CPU busy?)")
                lost["n"], lost["t"] = 0, time.time()


def set_mic_gain(name, percent):
    """Set the ALSA capture level of the card whose name contains `name`
    (the camera mic distorts at 100%)."""
    import re
    import subprocess
    try:
        cards = Path("/proc/asound/cards").read_text()
    except OSError:
        return
    for num, long_name in re.findall(r"^\s*(\d+) \[[^\]]*\]: [^\n]*\n\s*(.*)$", cards, re.M):
        if name.lower() in long_name.lower():
            r = subprocess.run(["amixer", "-c", num, "sset", "Mic", f"{percent}%", "capture"],
                               capture_output=True, text=True)
            status(f"mic capture level {percent}%" if r.returncode == 0 else f"could not set mic level: {r.stderr.strip()}")
            return


def open_mic(sd, args):
    if args.mic_gain is not None:
        set_mic_gain(args.mic, args.mic_gain)
    device = find_mic(args.mic)
    info = sd.query_devices(device if device is not None else sd.default.device[0])
    status(f"listening on {info['name']}")
    # USB mics often can't record at 16 kHz directly: use the mic's own rate
    try:
        sd.check_input_settings(device=device, channels=1, dtype="float32", samplerate=SAMPLE_RATE)
        rate = SAMPLE_RATE
    except Exception:  # noqa: BLE001
        rate = int(info["default_samplerate"])
    status(f"mic rate {rate} Hz")
    return device, rate


# ── streaming engine ────────────────────────────────────────────────
def run_streaming(args):
    import sherpa_onnx
    import sounddevice as sd

    m = Path(args.stream_model)
    status("loading streaming recogniser …")
    rec = sherpa_onnx.OnlineRecognizer.from_transducer(
        tokens=str(m / "tokens.txt"),
        encoder=str(m / "encoder-epoch-99-avg-1.int8.onnx"),
        decoder=str(m / "decoder-epoch-99-avg-1.int8.onnx"),
        joiner=str(m / "joiner-epoch-99-avg-1.int8.onnx"),
        num_threads=2, sample_rate=SAMPLE_RATE, feature_dim=80,
        decoding_method="greedy_search",
        # a sentence ends after this much quiet
        enable_endpoint_detection=True,
        rule1_min_trailing_silence=1.2, rule2_min_trailing_silence=0.5, rule3_min_utterance_length=20)
    stream = rec.create_stream()

    # backup: when a sentence ends, whisper (slower, more accurate) transcribes it too
    whisper = None
    if args.whisper_backup:
        try:
            from faster_whisper import WhisperModel
            status(f"loading whisper {args.model} as backup …")
            whisper = WhisperModel(args.model, device="cpu", compute_type="int8")
        except Exception as e:  # noqa: BLE001
            status(f"whisper backup unavailable ({e})")
    import numpy as np
    device, rate = open_mic(sd, args)
    sentence = []  # audio of the current sentence, at the mic's rate

    def whisper_check():
        audio = np.concatenate(sentence)[-int(6 * rate):]  # last 6 s is plenty
        if rate != SAMPLE_RATE:
            n = int(len(audio) * SAMPLE_RATE / rate)
            audio = np.interp(np.linspace(0, len(audio) - 1, n), np.arange(len(audio)), audio).astype(np.float32)
        t0 = time.perf_counter()
        segs, _ = whisper.transcribe(audio, beam_size=1, language="en", initial_prompt=args.prompt,
                                     condition_on_previous_text=False, temperature=0.0, without_timestamps=True)
        text = " ".join(x.text.strip() for x in segs).strip()
        debug(args, f"whisper backup [{time.perf_counter() - t0:.2f}s]: {text!r}")
        if text and listening(args)[0]:
            emit({"type": "transcript", "text": text.lower()})
            debug(args, f"  -> sent to mirror: {text.lower()!r}")

    last = ""
    for chunk in mic_chunks(sd, device, rate, args.chunk):
        # always feed the recogniser (it's cheap) so it stays warmed up
        stream.accept_waveform(rate, chunk)
        sentence.append(chunk)
        if len(sentence) > int(10 / args.chunk):  # keep at most ~10 s
            sentence.pop(0)
        while rec.is_ready(stream):
            rec.decode_stream(stream)

        on, changed = listening(args)
        if changed:  # a new affirmation: start a fresh sentence
            rec.reset(stream)
            last = ""
            sentence.clear()
            continue

        text = rec.get_result(stream).strip()
        if text and text != last:
            debug(args, f"hearing: {text!r}")
            if on:
                emit({"type": "transcript", "text": text.lower()})
                debug(args, f"  -> sent to mirror: {text.lower()!r}")
            last = text
        if rec.is_endpoint(stream):
            if last:
                debug(args, f"sentence: {last!r}")
                if whisper is not None and on:
                    whisper_check()
            rec.reset(stream)
            last = ""
            sentence.clear()


# ── whisper engine (previous behaviour) ─────────────────────────────
def run_whisper(args):
    import numpy as np
    import sherpa_onnx
    import sounddevice as sd
    from faster_whisper import WhisperModel

    status(f"loading whisper {args.model} …")
    recognizer = WhisperModel(args.model, device="cpu", compute_type="int8")

    cfg = sherpa_onnx.VadModelConfig()
    cfg.silero_vad.model = args.vad_model
    cfg.silero_vad.min_silence_duration = args.min_silence
    cfg.silero_vad.min_speech_duration = 0.2
    cfg.sample_rate = SAMPLE_RATE
    vad = sherpa_onnx.VoiceActivityDetector(cfg, buffer_size_in_seconds=30)
    window = cfg.silero_vad.window_size
    device, rate = open_mic(sd, args)

    def to_16k(x):
        if rate == SAMPLE_RATE:
            return x
        n = int(len(x) * SAMPLE_RATE / rate)
        return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)

    buffer = np.empty(0, dtype=np.float32)
    for chunk in mic_chunks(sd, device, rate, args.chunk):
        chunk = to_16k(chunk)
        on, _ = listening(args)
        if not on:
            vad.reset()  # nothing to listen for – don't spend CPU on transcription
            buffer = np.empty(0, dtype=np.float32)
            continue

        buffer = np.concatenate([buffer, chunk])
        while len(buffer) > window:
            vad.accept_waveform(buffer[:window])
            buffer = buffer[window:]

        while not vad.empty():
            utterance = np.array(vad.front.samples, dtype=np.float32)
            vad.pop()
            t0 = time.perf_counter()
            segments, _ = recognizer.transcribe(
                utterance, beam_size=1, language="en", initial_prompt=args.prompt,
                condition_on_previous_text=False, temperature=0.0, without_timestamps=True)
            text = " ".join(s.text.strip() for s in segments)
            debug(args, f"[{time.perf_counter() - t0:.2f}s] heard: {text!r}")
            if text and listening(args)[0]:
                emit({"type": "transcript", "text": text})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", default="streaming", choices=["streaming", "whisper"])
    ap.add_argument("--mic", default="USB", help="part of the input device name, or its index")
    ap.add_argument("--chunk", type=float, default=0.1, help="seconds of audio read at a time")
    ap.add_argument("--stream-model", default=str(STREAM_MODEL))
    ap.add_argument("--mic-gain", type=int, default=70, help="capture level %% to set on the mic (None to leave it)")
    ap.add_argument("--no-whisper-backup", dest="whisper_backup", action="store_false",
                    help="streaming engine: don't double-check finished sentences with whisper")
    # whisper engine only
    ap.add_argument("--model", default="tiny.en")
    ap.add_argument("--vad-model", default=str(HERE / "models" / "silero_vad.onnx"))
    ap.add_argument("--min-silence", type=float, default=0.25)
    ap.add_argument("--prompt", default="I am loved. I am successful. I am intelligent. I am capable. I am strong.",
                    help="biases whisper toward the affirmation words")
    ap.add_argument("--debug", action="store_true", help="print what it hears, and listen even when the mirror isn't asking")
    args = ap.parse_args()
    args_ref["args"] = args

    threading.Thread(target=read_commands, daemon=True).start()
    try:
        if args.engine == "streaming" and not (Path(args.stream_model) / "tokens.txt").exists():
            status(f"streaming model missing in {args.stream_model} – using whisper")
            args.engine = "whisper"
        (run_streaming if args.engine == "streaming" else run_whisper)(args)
    except ImportError as e:
        status(f"disabled – missing package ({e}); use the Lab 3 venv python")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
