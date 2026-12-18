#!/bin/sh
# Dark-mode friendly images (18 Dec 2026). Run next to full3x.png (Figma 3x export) and the 4 heading PNG exports.
# Headings / logo / barcode: background keyed out -> transparent, plus a thin white outline
# (invisible on the white email, keeps navy text readable when Gmail / Apple Mail turn the email dark).
mk(){ name=$1 pre=$2 outw=$3 it=$4 src=$5 dil=""; for i in $(seq $it); do dil="$dil,dilation"; done
  ffmpeg -loglevel error -y -i full3x.png -i "$src" -filter_complex "$pre,format=rgba,split=2[a][b];[a]lutrgb=r=255:g=255:b=255,format=gbrap$dil,format=rgba[h];[h][b]overlay=format=auto,scale=$outw:-2:flags=lanczos,format=rgba" -frames:v 1 img/$name.png; }
mk a-logo          "[0]crop=360:150:120:42,colorkey=0xFFFFFF:0.10:0.10"     216 3 full3x.png
mk c-intro-head    "[0]crop=1950:444:480:2160,colorkey=0xFAFAFA:0.06:0.08"  1066 5 full3x.png
mk c-intro-barcode "[0]crop=168:825:177:2145,colorkey=0xFAFAFA:0.06:0.08"   91 4 full3x.png
mk f-yt-head       "[0]crop=984:120:1428:10980,colorkey=0xFFFFFF:0.06:0.08" 538 4 full3x.png
mk g-nm-head       "[0]crop=2160:162:1068:13038,colorkey=0xF7F7F7:0.06:0.08" 1182 5 full3x.png
# t1..t4: same mk with "[1]format=rgba" on the transparent heading exports, 5 outline steps.
# Stamp/map: transparent, no outline (crop stops before the intro box border).
ffmpeg -loglevel error -y -i full3x.png -vf "crop=1170:1032:2520:2016,colorkey=0xFAFAFA:0.04:0.06,scale=638:-2:flags=lanczos,format=rgba" -frames:v 1 img/c-intro-stamp.png
# Social icons: circle kept, corners transparent.
for i in 1 2 3 4 5 6; do x=$((358+(i-1)*101)); ffmpeg -loglevel error -y -i full3x.png -vf "crop=171:171:$((x*3)):15696,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte(hypot(X-85,Y-85),85.5),255,0)',scale=108:108:flags=lanczos" -frames:v 1 img/i-s$i.png; done
