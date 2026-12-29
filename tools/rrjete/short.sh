#!/bin/bash
# bash short.sh <foto.jpg> <dalja.mp4> : YouTube Short 1080x1920, 10 s, me muzikë pa të drejta autori
set -e
D=$(dirname "$0"); T=$(mktemp -d)
if [ -n "$MUZIKA" ]; then cp "$MUZIKA" "$T/m.wav"; else python3 "$D/muzika.py" ${LLOJI:-lajm} 10 "$T/m.wav"; fi
ffmpeg -v error -y -loop 1 -framerate 30 -t 10 -i "$1" -i "$T/m.wav" -filter_complex \
"color=c=0x071330:s=1080x1920:d=10[bg];[0:v]scale=1080:1350,zoompan=z='1+0.0004*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1350:fps=30[f];[bg][f]overlay=0:285,format=yuv420p,fade=in:st=0:d=0.4,fade=out:st=9.4:d=0.6[v];[1:a]afade=in:st=0:d=0.5,afade=out:st=9:d=1[a]" \
-map "[v]" -map "[a]" -c:v libx264 -crf 20 -c:a aac -b:a 160k -shortest "$2"
rm -rf "$T"
