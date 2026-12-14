#!/usr/bin/env bash
# Downloads the streaming speech model used by voice_listener.py (~128 MB download, 42 MB kept).
set -euo pipefail
cd "$(dirname "$0")/models"
N=sherpa-onnx-streaming-zipformer-en-20M-2023-02-17
TMP=$(mktemp -d)
curl -fL -o "$TMP/m.tar.bz2" "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$N.tar.bz2"
tar xjf "$TMP/m.tar.bz2" -C "$TMP" "$N/tokens.txt" "$N/encoder-epoch-99-avg-1.int8.onnx" \
    "$N/decoder-epoch-99-avg-1.int8.onnx" "$N/joiner-epoch-99-avg-1.int8.onnx"
mkdir -p streaming-en-20M
cp "$TMP/$N"/tokens.txt "$TMP/$N"/*.int8.onnx streaming-en-20M/
rm -rf "$TMP"
echo "streaming model ready in $(pwd)/streaming-en-20M"
