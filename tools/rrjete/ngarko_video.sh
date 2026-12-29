#!/bin/bash
# bash ngarko_video.sh <skedari.mp4> '<URL-ja e nënshkruar nga vidiq_video_upload, siç vjen në komandë, me \0NNN>'
F="$1"; U=$(printf '%b' "$2"); N=$(wc -c < "$F" | tr -d ' ')
X=$(curl -q -sS -g --connect-timeout 30 -m 60 -o /dev/null -D - -X POST -H "x-goog-resumable: start" -H "x-upload-content-type: video/mp4" -H "x-upload-content-length: $N" -H "Content-Length: 0" "$U" | tr -d '\r' | grep -i '^location:' | tail -n1 | sed 's/^[^:]*: *//')
[ -n "$X" ] || { echo "GABIM: nuk u mor lidhja e ngarkimit për $F"; exit 1; }
curl -q -sS -g -o /dev/null -w "$(basename "$F") %{http_code}\n" -X PUT -T "$F" "$X"
