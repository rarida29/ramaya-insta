#!/usr/bin/env bash
# Usage: reel_build.sh <spec.json> <sortie.mp4>  (6 images 1080x1920, 3,2 s chacune, fondu)
set -e
spec=$1; out=$2; python3 gen.py "$spec"; d=$(python3 -c "import json;print(json.load(open('$spec'))['out'])")
cd "$d"; args=""; for i in 1 2 3 4 5 6; do args="$args -loop 1 -t 3.2 -i s0$i.jpg"; done
Z="scale=1188:2112,zoompan=z='min(zoom+0.0009,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=96:s=1080x1920:fps=30,setsar=1"
ffmpeg -y -loglevel error $args -f lavfi -t 17.2 -i anullsrc=r=44100:cl=stereo -filter_complex "[0]$Z[v0];[1]$Z[v1];[2]$Z[v2];[3]$Z[v3];[4]$Z[v4];[5]scale=1080:1920,fps=30,setsar=1[v5];[v0][v1]xfade=transition=fade:duration=0.4:offset=2.8[a1];[a1][v2]xfade=transition=fade:duration=0.4:offset=5.6[a2];[a2][v3]xfade=transition=fade:duration=0.4:offset=8.4[a3];[a3][v4]xfade=transition=fade:duration=0.4:offset=11.2[a4];[a4][v5]xfade=transition=fade:duration=0.4:offset=14.0,format=yuv420p[out]" -map "[out]" -map 6:a -shortest -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 128k -movflags +faststart "$out"
