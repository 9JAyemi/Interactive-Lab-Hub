# Final Project: Interactive Affirmations Mirror

**Alina Patel (ap2599), Pallavi Srinivas (ps2269), Abiola Bolaji (ab3394), Pallavi Khanna (pk633)**

![The finished mirror](imgs/final_mirror.jpg)

**Videos and photos:** [Google Drive folder](https://drive.google.com/drive/folders/1Dh0bAfG0Ozwig8FJO-cyh2Xe8I9Ckyhf?usp=sharing)

---

## Contents

1. [Overview](#overview)
2. [Ideation](#ideation)
3. [Plan](#plan)
4. [Design Process](#design-process)
   1. [Storyboarding](#1-storyboarding)
   2. [Creating the Visuals](#2-creating-the-visuals)
   3. [Making the Pi Interactive](#3-making-the-pi-interactive)
   4. [Creating the Mirror Frame](#4-creating-the-mirror-frame)
   5. [Adding the LEDs](#5-adding-the-leds)
5. [Final Product](#final-product)
6. [How to Rebuild and Run It](#how-to-rebuild-and-run-it)
7. [Iteration](#iteration)
8. [User Testing](#user-testing)
9. [Video](#video)
10. [Reflection](#reflection)
11. [Group Work Distribution](#group-work-distribution)

---

## Overview

We created a smart mirror that encourages users to practice self-care through three modes: **Confident**, **Calm**, and **Stretch**. In Confident mode, the mirror shows affirmations for the user to say out loud, and it moves to the next affirmation only after the user has said the current one. Calm mode guides users through box breathing exercises, and Stretch mode leads them through guided stretches.

Users choose a mode with hand gestures in front of the mirror's camera. To make the interaction more intuitive, we added LED lights around the mirror's frame for visual feedback. The lights flash or change colour in response to the user's gestures, which shows that the mirror has recognized the input and is moving to the next screen.

The screen sits behind a two-way mirror. Everything drawn in black stays reflective, so the user sees their own reflection *inside* the visuals. When they say "I am strong", they are saying it to themselves. All speech recognition and gesture detection runs **offline on the Raspberry Pi**, so no audio or video leaves the device.

---

## Ideation

Before building anything or starting the design process, our first step was to decide which interactive device to build. We had two options: a smart mirror that gives users affirmations, and an interactive coffee table.

**Interactive Coffee Table:** a coffee table with interactive features that encourage people to mix and get to know each other at large parties.
- *Problem:* cliques form easily at parties. People stay with those they already know instead of widening their circle and meeting new people.
- *Approach:* games are a reliable way to build connection and help people feel comfortable with each other.
- *Idea:* a coffee table with games that draw in the people using it.

**Interactive Affirmations Mirror:**
- A smart mirror with two modes: Confident and Calm.
- Interface: water lilies float near the bottom of a tabletop arch mirror and open (bloom) or close as the user moves through the interaction. An LED outline around the mirror gradually glows brighter, dimmer, or a different colour depending on the mode.
  - **Mode 1: Confident**
    - The mirror shows one affirmation at a time and asks the user to say it out loud twice. Voice detection could register each repetition, with a touch or button option if voice sensing is unreliable.
    - As the user completes about 5–7 affirmations, the water lilies gradually open and the mirror's warm pink or golden outline grows brighter.
    - At the end, the pond reaches its fullest bloom and the mirror gives a short, encouraging message.
  - **Mode 2: Calm**
    - The mirror guides the user through a few slow breathing cycles, with a simple cue for when to inhale, hold, and exhale.
    - The user follows the cues at their own pace. As the session goes on, the outline light gradually softens and dims from blueish-purple to no light, while the pond becomes still and the lilies gently close.
    - The scene can shift to a quieter, night-time look with subtle stars or fireflies, then end with a gentle prompt to wind down or return to their day.

| Confident concept | Calm concept |
| :---: | :---: |
| ![Confident concept sketch](imgs/concept_confident.jpg) | ![Calm concept sketch](imgs/concept_calm.jpg) |

After researching both concepts, we chose the interactive affirmations mirror. Its scope was better defined and it focused on one theme, while the coffee table had many possible uses. Given our time and resources, the mirror was the more feasible project.

---

## Plan

To understand how to make the mirror and to finish it by the deadline, we wrote a plan covering our timeline, how we would build the mirror, the materials we needed, and a fall-back plan.

**Team and roles**

- **Pallavi Khanna:** hardware (building the mirror), helping with storyboarding, UI, and animations
- **Pallavi Srinivas:** storyboarding/UI design, visuals and animations in [p5.js](https://p5js.org/) (generative art pieces as animations on the mirror), hardware
- **Alina Patel:** experience design, visuals/animations, hardware support
- **Abiola Bolaji:** hardware and physical engineering

**Big idea.** A smart mirror with two modes, Confident and Calm (Stretch was added later). Water lilies float near the bottom of the mirror and open or close as the user moves through the interaction, while an LED outline around the mirror glows brighter, dimmer, or a different colour depending on the mode.

**Timeline**

| Milestone | Date |
| :--- | :--- |
| Experience design / visuals | November 30 |
| Hardware | December 5 |
| Iterative testing | December 5–10 |
| Final presentation | December 7 |
| Documentation | December 14 |

**Parts**

*Mirror and display*
- 18 × 24-inch two-way mirror acrylic
- HDMI monitor (we used an ASUS monitor, stood on its side behind the mirror)
- Micro-HDMI-to-HDMI cable to connect the Raspberry Pi 5 to the monitor

*Electronics and interaction*
- Raspberry Pi 5
- MicroSD card, 32 GB or larger
- USB-C power supply for the Pi
- 5 V addressable RGB LED strip. We planned about 2.5 m at 30 LEDs/m and ended up using a full 5 m reel at 60 LEDs/m (300 LEDs).
- 5 V 5 A power supply for the LED strip
- USB webcam with a built-in microphone (gestures and voice)
- 2 push buttons (backup input)

*Frame*
- Plywood, screws, and a metal bracket to hold the monitor

**Fall-back plan.** An interactive coffee table with a simpler musical interaction (streaming, music-reactive LEDs, or a music visualizer). Within the mirror itself, every input also has a backup: if the camera fails, the GPIO buttons still work. If voice fails, button A or a thumbs up moves to the next affirmation. If the LED strip fails, the sketch can draw the LED outline on screen (press `L`).

**Visualizer:** <https://editor.p5js.org/pallvisrinivas/sketches/MJa5ypkMr>

---

## Design Process

### 1. Storyboarding

We drew interaction storyboards to map out the user experience for each of the mirror's three modes. They helped us picture how users would choose a mode with hand gestures, follow the on-screen instructions, and get feedback from the animations and LED lights.

**Confident:** the user makes a fist to choose Confident, and the mirror shows an affirmation. The user says it out loud, voice recognition detects it, and the LEDs blink. The lilies and the LED colour change to show progress.

![Confident storyboard](imgs/storyboard_confident.jpg)

**Calm and Stretch:** in Calm, the LEDs light up around the frame in segments along with the breathing timer while the user follows the inhale, hold, and exhale prompts. In Stretch, the user shows an open palm and the mirror introduces each stretch with a short countdown to get ready. During the hold, the LEDs light up in sequence with the timer. A final message is shown at the end of every mode.

| Calm | Stretch |
| :---: | :---: |
| ![Calm storyboard](imgs/storyboard_calm.jpg) | ![Stretch storyboard](imgs/storyboard_stretch.jpg) |

### 2. Creating the Visuals

We agreed on the visuals after talking through the storyboards. We wanted calming visuals that support the feeling of guided meditation and self-care. Instead of making key-frame animations for every possible state, we decided generative art was the best way to make interactive visuals that respond to many kinds of input.

As a team, we chose [p5.js](https://p5js.org/), a web-based generative art library that lets us make designs that respond to different kinds of input. We used Claude Code to help write the code for the visuals. The first component we designed was the lotus flowers, because we wanted them to open and close on cue. The lighting and colours of the lotuses change smoothly between times of day and between modes. Once the lotuses were finished, the visualizer still didn't have the modes we wanted: Confident, Calm, and Stretch.

![Lotus visuals: night and day looks](imgs/lotus_visuals.jpg)

We added Confident and Calm modes to prompt the user to repeat positive affirmations and practise mindful breathing. In Confident mode, the device's microphone picks up what the user says and checks whether it matches the affirmation on screen. Only then does the next affirmation appear.

When we first played the visualizer on the Pi's monitor, we found it had to be rotated 90 degrees to fill the whole screen, because the monitor is stood on its side. At first we rotated the drawing inside the sketch (`CONFIG.rotation`, or the `R` key). In the final MagicMirror setup, the Pi's display settings rotate the screen instead, so `CONFIG.rotation` is `0`. We also tested with the two-way mirror in front of the screen to get a feel for what the device would look and feel like to a user.

![First test with the two-way mirror](imgs/first_mirror_test.jpg)

The visuals looked good on a normal computer screen and on the monitor, but they were far too dull to see easily through the two-way mirror. To fix this, we made the colours in the visualizer brighter and more vibrant, since they would get duller again once the frame and the two-way mirror were in place. Later we also set the monitor's own brightness to its maximum from the Pi (see `screen_brightness.py` below).

![Brighter visuals](imgs/brighter_visuals.jpg)

### 3. Making the Pi Interactive

A p5 sketch in a browser can't read a camera gesture, use GPIO buttons, drive an LED strip, or recognize speech offline. The browser's speech API needs Google's cloud service and doesn't work inside the Pi's kiosk browser. To connect the sketch to the hardware, we run it inside [MagicMirror² v2.38](https://github.com/MagicMirrorOrg/MagicMirror) with a custom module, [`MMM-LilyMirror`](MagicMirror/modules/MMM-LilyMirror/), that links it to the Pi's sensors and lights.

#### The interaction flow

```
           thumbs up                         fist / thumbs up / open palm
  IDLE  ─────────────►  MENU  ─────────────────────────────────────────►  CONFIDENT / CALM / STRETCH
  affirmation every     "How do you want to feel?"                        │
  15 s, LEDs cycle      back to IDLE after 60 s with no input            │ thumbs down
     ▲                     ▲                                              │
     │                     └──────────────────────────────────────────────┘
     └──────────── "Carry this with you today" / "Well done" ────────────┘
```

| Mode | Gesture | What happens |
| :--- | :--- | :--- |
| **Confident** | ✊ Fist | Five affirmations ("I am loved", "I am successful", "I am intelligent", "I am capable", "I am strong") appear one at a time. When the mirror hears the last word, the LEDs blink, the lilies open a little more, and the lights move from pink to gold. It ends with "Carry this with you today". |
| **Calm** | 👍 Thumbs up | Five rounds of breathing (inhale 4 s, hold 4 s, exhale 5 s) with a circle that grows and shrinks. The scene switches to night, the lilies close a little after each round, and the periwinkle lights dim. Soft music fades in. |
| **Stretch** | ✋ Open palm | Four stretches (neck left, neck right, overhead reach, chest opener). Each has 5 s to get into position and a 30 s hold with a countdown ring, while the LEDs fill up both sides of the frame. |

A 👎 thumbs down leaves any mode and returns to the menu.

| Input | Detected by | Meaning |
| :--- | :--- | :--- |
| 👍 Thumbs up | Camera (MediaPipe hands) | Button **A**: wake, choose Calm, next |
| 👎 Thumbs down | Camera | Button **B**: back / exit |
| ✋ Open palm | Camera | Button **C**: choose Stretch |
| ✊ Fist | Camera | Button **D**: choose Confident |
| Saying the affirmation | Webcam microphone (offline speech) | Moves to the next affirmation in Confident |
| Push buttons | GPIO17 / GPIO27 | Buttons A / B (backup) |
| Keyboard `A` `B` `C` `D` | Keyboard | Testing without hardware |

#### System architecture

```
 INPUT                         COMPUTATION (Raspberry Pi 5)                              OUTPUT
 ─────                         ───────────────────────────                               ──────
                       ┌───────────────────── MagicMirror² (Electron) ─────────────────────┐
                       │                                                                    │
                       │  MMM-LilyMirror.js (browser side)                                  │
                       │    └─ iframe: sketch/index.html                                    │
                       │         ├─ mirror-bridge.js  (stands in for the Web Speech API)    │   HDMI ──► monitor behind
                       │         └─ sketch.js         (p5.js lilies, flow, getLedState())   │──────────► two-way acrylic
                       │                    ▲ pressA/B/C/D()        │ LED colour (every 50 ms)
                       │                    │ transcripts           ▼                        │
                       │  node_helper.js (Node side): starts the 3 Python helpers and       │
                       │  passes JSON lines between them and the sketch                     │
                       └─────────▲────────────────────▲──────────────────────┬─────────────┘
                                 │                    │                      │
 USB webcam ──► gesture_listener.py         voice_listener.py ◄── webcam mic │ {"cmd":"led",...}
                (MediaPipe hands,           (sherpa-onnx streaming            ▼
                 Lab 5 venv)                 Zipformer, Lab 3 venv)    mirror_hw.py ──► GPIO2 ──► WS2812 LED strip
                                                                       (gpiozero + Pi 5     (300 LEDs, 5 V 5 A supply)
 Push buttons ──► GPIO17 / GPIO27 ──────────────────────────────────►   NeoPixel driver)
                                                                       screen_brightness.py ──► monitor brightness (DDC/CI)
```

**Messages (JSON lines over stdin/stdout)**

| From → To | Message |
| :--- | :--- |
| Python → mirror | `{"type":"button","button":"A"}` |
| Python → mirror | `{"type":"transcript","text":"I am loved"}` |
| Python → mirror | `{"type":"status","message":"..."}` |
| Mirror → `mirror_hw.py` | `{"cmd":"led","color":[255,50,150],"brightness":0.8,"fill":0.4,"from":"both"}` |
| Mirror → `voice_listener.py` | `{"cmd":"listen","on":true}` (the mic only listens while an affirmation is on screen) |

**Where computation happens, and why.** Everything runs on the Pi. The sketch decides *what counts*: for example, the list of accepted words for each affirmation is in `sketch.js`. The Python helpers only report what they see and hear. This kept the visuals and the hardware separate, so the team could keep changing the experience in the p5 web editor and pull it onto the Pi with one script (`update-sketch.sh`) without touching the hardware code. The visualizer stays as it is in the p5 editor: `mirror-bridge.js` loads before it and puts the Pi's offline speech recognizer in place of the browser's.

#### Code

All of the code is in [`MagicMirror/`](MagicMirror/).

| File | What it does |
| :--- | :--- |
| [`config/config.js`](MagicMirror/config/config.js) | Loads MMM-LilyMirror full screen and sets the pins, LED count, brightness, microphone, and Python environments |
| [`MMM-LilyMirror.js`](MagicMirror/modules/MMM-LilyMirror/MMM-LilyMirror.js) | Shows the sketch in a full-screen iframe, sends buttons, gestures, and transcripts to it, and reads `getLedState()` every 50 ms |
| [`node_helper.js`](MagicMirror/modules/MMM-LilyMirror/node_helper.js) | Starts the Python helpers, passes JSON lines back and forth, restarts a helper if it crashes (up to 5 times), and sets the monitor brightness at start-up |
| [`sketch/sketch.js`](MagicMirror/modules/MMM-LilyMirror/sketch/sketch.js) | The p5.js visualizer: water, lilies, text, the Idle → Menu → Confident/Calm/Stretch flow, LED colours, and music. Every setting is in `CONFIG` at the top |
| [`sketch/mirror-bridge.js`](MagicMirror/modules/MMM-LilyMirror/sketch/mirror-bridge.js) | Stands in for the browser's `SpeechRecognition` (which needs Google's cloud and doesn't work in Electron) and passes on transcripts from the Pi's offline recognizer, so `sketch.js` runs unchanged |
| [`hardware/gesture_listener.py`](MagicMirror/modules/MMM-LilyMirror/hardware/gesture_listener.py) | Turns MediaPipe hand landmarks into thumbs up / down / open palm / fist. A gesture has to be held for 0.5 s, followed by a 1.5 s cooldown |
| [`hardware/voice_listener.py`](MagicMirror/modules/MMM-LilyMirror/hardware/voice_listener.py) | Offline speech. Default: a sherpa-onnx streaming Zipformer that reacts about 0.3 s after the last word. Alternative: Silero VAD + faster-whisper `tiny.en` (about 1.4 s) |
| [`hardware/mirror_hw.py`](MagicMirror/modules/MMM-LilyMirror/hardware/mirror_hw.py) | GPIO buttons (gpiozero) and the LED strip (Pi 5 NeoPixel driver, or `pi5neo` over SPI) |
| [`hardware/screen_brightness.py`](MagicMirror/modules/MMM-LilyMirror/hardware/screen_brightness.py) | Turns the monitor's own brightness up to the maximum over HDMI (DDC/CI), so the picture shows through the acrylic |
| [`hardware/led_test.py`](MagicMirror/modules/MMM-LilyMirror/hardware/led_test.py), [`led_count.py`](MagicMirror/modules/MMM-LilyMirror/hardware/led_count.py) | Test the LED strip and count its LEDs |
| [`hardware/get_models.sh`](MagicMirror/modules/MMM-LilyMirror/hardware/get_models.sh) | Downloads the streaming speech model (not stored in git) |
| [`update-sketch.sh`](MagicMirror/modules/MMM-LilyMirror/update-sketch.sh) | Pulls the latest `sketch.js` from the team's p5 web editor sketch |

**Gesture detection.** MediaPipe returns 21 landmarks for each hand.
- *Thumbs up/down:* the four fingers must be curled (each fingertip closer to the wrist than its middle joint), and the thumb must be stretched out and point mostly straight up or down, past every other landmark.
- *Open palm:* all four fingers are straight and pointing up, with the thumb out to the side.
- *Fist:* every finger is curled and the thumb is tucked against them.

```python
# hardware/gesture_listener.py
vertical = dy / (math.hypot(dx, dy) + 1e-6)          # thumb direction, -1 = straight up
if vertical < -0.7 and lm[tip][1] < min(others) - margin:
    return "up"
if vertical > 0.7 and lm[tip][1] > max(others) + margin:
    return "down"
```

**Voice.** The microphone only listens while an affirmation is on screen. Partial transcripts are sent while the person is still speaking, and the sketch checks them against that affirmation's `accept` list. For "I am loved", hearing `loved`, `love`, or `loves` counts.

```js
// sketch/sketch.js
{ text: 'I am loved',       accept: ['loved', 'love', 'loves'] },
{ text: 'I am successful',  accept: ['successful', 'success', 'successfully'] },
```

**LEDs.** The sketch's `getLedState()` returns a colour, a brightness, and, during countdowns, a `fill` value (how much of the strip is lit). MMM-LilyMirror reads it every 50 ms and sends it to `mirror_hw.py` only when it changes.

| State | LED behaviour |
| :--- | :--- |
| Idle / menu | Slow fade through blue → white → pink → purple |
| Confident | Pink, moving to gold as affirmations are completed. Blinks 3 times after each one |
| Calm | Periwinkle, dimming after each breathing round. The strip fills up both sides of the frame during each phase |
| Stretch | Soft periwinkle that brightens as you go. The strip fills up during each 30 s hold |

#### Wiring

| From | To |
| :--- | :--- |
| Button A | GPIO17 (physical pin 11) and GND |
| Button B | GPIO27 (physical pin 13) and GND |
| LED strip DIN | GPIO2 (physical pin 3) |
| LED strip 5 V / GND | 5 V 5 A supply |
| Supply GND | Pi GND (shared ground) |
| Monitor | Pi micro-HDMI |
| Webcam (camera + mic) | Pi USB |

LED brightness is capped at `0.175` in `config.js`. A full 300-LED strip at full white would draw far more than the 5 A supply can give. About 0.35 is the safe maximum for that supply, and we use half of it.

### 4. Creating the Mirror Frame

We couldn't find a frame without a glass pane that would hold both the monitor and the mirror properly, so we decided to build our own. Our first step was to work out which pieces we needed. To do that, we drew a blueprint of how we wanted the frame to look, along with the dimensions of each piece.

![Frame blueprint](imgs/frame_blueprint.jpg)

The blueprint shows how we wanted the mirror to be built. Our goal was for it to look like a vanity mirror and to hide the monitor. We used plywood for the frame and screws to hold the parts together.

![Frame measurements](imgs/frame_measurements.jpg)

To design the frame, we measured the monitor and the mirror, which told us which pieces of wood we needed (shown above). These included pieces for the edges of the mirror, pieces to hide the monitor, and pieces to hold the monitor in place.

- **Mirror edges:** four thin trapezoids, so the corners would fit without overlapping
  - 20 × 2 in (height)
  - 26 × 2 in (width)
- **Box that hides the monitor:** four rectangles
  - 19 × 2.5 in (height)
  - 24 × 2.5 in (width)
- **Monitor supports:** three pieces, 19 × 1 in

Once all the pieces were cut, we started assembling the frame.

| | |
| :---: | :---: |
| ![Assembling the frame](imgs/frame_assembly.jpg) | ![The frame box](imgs/frame_box.jpg) |

The three pieces we cut to hold the monitor turned out to be too long. We found a metal bracket that let us attach the monitor to one of the supports, which we then fixed to the frame.

| | |
| :---: | :---: |
| ![Monitor in the frame](imgs/frame_monitor_1.jpg) | ![Monitor held by the support](imgs/frame_monitor_2.jpg) |

Here is the mirror with the frame finished:

![Finished frame](imgs/frame_done.jpg)

### 5. Adding the LEDs

As a final touch, we added the LED strip around the frame. As described above, the LEDs tell the user that the system has received their input. They also give other cues, such as a progress bar for the stretch and breathing countdowns.

---

## Final Product

After putting everything together, including the Pi and the visualizer, this is what the final product looked like:

| | |
| :---: | :---: |
| ![Final mirror with LEDs](imgs/final_leds.jpg) | ![Final mirror in Confident mode](imgs/final_mirror.jpg) |

---

## How to Rebuild and Run It

Tested on a Raspberry Pi 5 running Raspberry Pi OS (Bookworm, Wayland).

**1. MagicMirror**

```bash
cd ~/Interactive-Lab-Hub/FinalProject/MagicMirror
npm install            # node_modules is not in git
```

**2. Python environments.** The mirror uses three virtual environments. Two of them are the ones from earlier labs:

```bash
# LED strip + buttons
cd ~/Interactive-Lab-Hub/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware
python3 -m venv .venv
.venv/bin/pip install gpiozero lgpio Adafruit-Blinka adafruit-circuitpython-neopixel Adafruit-Blinka-Raspberry-Pi5-Neopixel

# voice: Lab 3 venv (faster-whisper, sounddevice) + sherpa-onnx, and the streaming model
"$HOME/Interactive-Lab-Hub/Lab 3/.venv/bin/pip" install sherpa-onnx
./get_models.sh

# gestures: Lab 5 venv (mediapipe, opencv), nothing extra needed
```

The paths to these environments are set in [`config/config.js`](MagicMirror/config/config.js) (`python`, `voicePython`, `gesturePython`).

**3. Test each part on its own** (stop the mirror first):

```bash
cd ~/Interactive-Lab-Hub/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware
.venv/bin/python led_test.py                                                # pink, gold, periwinkle, running dot
.venv/bin/python mirror_hw.py --button-a 17 --button-b 27 --led-pin D2 --led-count 300   # press the buttons
"$HOME/Interactive-Lab-Hub/Lab 5/.venv/bin/python" gesture_listener.py --debug    # show a thumbs up
"$HOME/Interactive-Lab-Hub/Lab 3/.venv/bin/python" voice_listener.py --mic "Usb Audio Device" --debug   # say "I am loved"
python3 screen_brightness.py --get
```

**4. Start the mirror**

```bash
cd ~/Interactive-Lab-Hub/FinalProject/MagicMirror
npm start
```

**Developer keys** (on the mirror): `A` `B` `C` `D` = buttons, `H` = status line, `L` = preview the LED outline on screen, `F` = fullscreen, `R` = rotate.

**Changing the visuals.** The visualizer is developed in the p5 web editor. To pull the latest version onto the Pi (the current `sketch.js` is kept as `sketch.js.bak`):

```bash
cd ~/Interactive-Lab-Hub/FinalProject/MagicMirror/modules/MMM-LilyMirror
./update-sketch.sh
```

---

## Iteration

| Version | What changed | Why |
| :--- | :--- | :--- |
| v1: p5 editor | Lotus visuals with day and night looks, then the Confident / Calm flow, using the browser's speech API and keyboard A/B | A quick prototype of the experience |
| v2: brighter visuals | More saturated, brighter colours; visualizer rotated 90° | The first test behind the two-way mirror was far too dull, and the monitor is stood on its side |
| v3: on the Pi | MagicMirror module, GPIO buttons, LED strip following `getLedState()`, offline voice with faster-whisper | The browser speech API doesn't work inside MagicMirror's Electron, and the mirror should work without internet |
| v4: gestures | Camera thumbs up / down replaced the buttons as the main input, matching the storyboards | Reaching for buttons on the side of a mirror felt awkward, and a touch-free mirror fits a bathroom or vanity |
| v5: faster voice | Streaming Zipformer instead of whisper | Waiting about 1.4 s after each affirmation broke the rhythm. Streaming reacts about 0.3 s after the last word |
| v6: Stretch and polish | Stretch mode, open palm / fist gestures, music, countdown fill on the LEDs, full 5 m LED strip, monitor brightness set over HDMI, the custom plywood frame | \*\*\***fill in: feedback from testing / check-off that led to these**\*\*\* |

---

## User Testing

\*\*\***Test with people outside the team. For each test, document:**\*\*\*

- **Who** (no full names needed) and **where** (e.g. the final presentation on Dec 7)
- **What we asked them to do**, and what we told them beforehand
- **Photos / video** of them using it
- **What did they expect before trying?**
- **What surprised them? Where did they get stuck?** (e.g. which gestures were hard to make, which words were misheard)
- **What would they change?**
- **What we changed because of it**

| Tester | Mode(s) tried | Observations | Quotes |
| :--- | :--- | :--- | :--- |
| | | | |
| | | | |

---

## Video

**Videos and photos (Google Drive):** <https://drive.google.com/drive/folders/1Dh0bAfG0Ozwig8FJO-cyh2Xe8I9Ckyhf?usp=sharing>

---

## Reflection

\*\*\***Fill in as a team:**\*\*\*

- **What worked well?**
- **What was harder than expected?** (Possible starting points: getting speech recognition to run offline inside Electron; telling a thumbs up from a fist reliably; making the picture bright enough through the acrylic; monitor supports that were too long; powering 300 LEDs.)
- **What we learned / wish we knew at the start**
- **What we would do next**

---

## Group Work Distribution

| Team member | Planned role | Contributions |
| :--- | :--- | :--- |
| Pallavi Khanna | Hardware (building the mirror), storyboarding, UI and animations | \*\*\***fill in**\*\*\* |
| Pallavi Srinivas | Storyboarding/UI design, p5.js visuals and animations, hardware | \*\*\***fill in**\*\*\* |
| Alina Patel | Experience design, visuals/animations, hardware support | \*\*\***fill in**\*\*\* |
| Abiola Bolaji | Hardware and physical engineering | \*\*\***fill in**\*\*\* |

\*\*\***Also submit the group work distribution questionnaire.**\*\*\*
