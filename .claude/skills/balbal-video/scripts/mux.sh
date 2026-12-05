#!/bin/bash
# mux.sh slug: render out/<slug>.html to video and add out/<slug>.wav, normalised to -14 LUFS -> out/balbal-<slug>.mp4
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "${BALBAL_VIDEO_WORK:-/tmp/balbal-video}"
node "$HERE/render.js" "$PWD/out/$1.html" video "$PWD/out/$1-v.mp4"
ffmpeg -v error -y -i "out/$1-v.mp4" -i "out/$1.wav" -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "out/balbal-$1.mp4"
rm "out/$1-v.mp4"
echo "done $PWD/out/balbal-$1.mp4"
