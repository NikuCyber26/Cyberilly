# Përdorimi: bash bej.sh <emri-html-pa-.html> <kohezgjatja> <goditjet,me,presje> <fundi> <dalja.mp4>
# Shembull: bash bej.sh mashtrim-banka 21 0.2,3.6,8.4,10.3 16.7 /home/user/video/reel-mashtrim-banka.mp4
set -e; cd "$(dirname "$0")"
f=$1; kz=$2; hits=$3; fundi=$4; out=$5
node xhiro.js $f.html $kz /tmp/kuadrot-$f > /dev/null
python3 -I muzika_tension.py $kz /tmp/muz-$f.wav $hits $fundi > /dev/null
ffmpeg -y -loglevel error -framerate 30 -i /tmp/kuadrot-$f/%04d.jpg -i /tmp/muz-$f.wav -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -profile:v high -c:a aac -b:a 192k -shortest -movflags +faststart "$out"
rm -rf /tmp/kuadrot-$f /tmp/muz-$f.wav; echo "gati $out $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")"
