#!/bin/zsh
# usage: DY="..." MY="..." slice.sh desktop3x.png mobile3x.png outdir
set -e
DS=$1; MS=$2; O=$3; mkdir -p $O $O.tmp
H=${0:A:h}; PY=$H/venv/bin/python
ff(){ ffmpeg -loglevel error -y "$@"; }
names=(header hero intro theme coffee head2 night head3 wonder head4 airports reels ythead yt never discover friend)
deco=(theme head2 head3 head4 ythead never discover friend)
ys=(${=DY}); ms=(${=MY})
for i in {1..17}; do
  n=$(printf %02d $i); nm=${names[$i]}
  y0=${ys[$i]}; y1=${ys[$((i+1))]}
  ff -i $DS -vf "crop=3840:$(( (y1-y0)*3 )):0:$((y0*3))" $O.tmp/d.png
  if (( ${deco[(Ie)$nm]} )); then $PY -I $H/deco.py $O.tmp/d.png $O.tmp/d.png ${DF:-1.5} 36; fi
  ff -i $O.tmp/d.png -vf "scale=1800:-2:flags=lanczos,format=yuvj444p" -q:v 5 $O/dx$n-$nm.jpg
  y0=${ms[$i]}; y1=${ms[$((i+1))]}
  ff -i $MS -vf "crop=1200:$((y1-y0)):0:$y0" $O.tmp/m.png
  if (( ${deco[(Ie)$nm]} )); then $PY -I $H/deco.py $O.tmp/m.png $O.tmp/m.png ${MF:-1.3} 24; fi
  ff -i $O.tmp/m.png -vf "scale=1000:-2:flags=lanczos,format=yuvj444p" -q:v 5 $O/mb$n-$nm.jpg
done
xs=(0 438 539 640 740 842 1280); iy=${ys[18]}; iy1=${ys[19]}
for k in {1..6}; do x0=${xs[$k]}; x1=${xs[$((k+1))]}
  ff -i $DS -vf "crop=$(( (x1-x0)*3 )):$(( (iy1-iy)*3 )):$((x0*3)):$((iy*3)),scale=$(( (x1-x0)*1800/1280 )):$(( (iy1-iy)*1800/1280 )):flags=lanczos,format=yuvj444p" -q:v 5 $O/dx18-s$k.jpg; done
mx=(0 260 422 584 746 908 1200); my=${ms[18]}; my1=${ms[19]}
for k in {1..6}; do x0=${mx[$k]}; x1=${mx[$((k+1))]}
  ff -i $MS -vf "crop=$((x1-x0)):$((my1-my)):$x0:$my,scale=$(( (x1-x0)*1000/1200 )):$(( (my1-my)*1000/1200 )):flags=lanczos,format=yuvj444p" -q:v 5 $O/mb18-s$k.jpg; done
rm -rf $O.tmp
