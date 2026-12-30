. /tmp/cv/env.sh; cd /home/claude/ag/e03/uptimez/season-2/episodes/inserts/her-version; i=4

while read -r g; do set -- $g; names=""; s0=$2; n=0; while [ $# -gt 0 ]; do names="$names $1"; n=$((n+$3)); shift 3; done; i=$((i+1)); s=$(printf %02d $i)
python3 film_v1.py /tmp/hv $names > /tmp/hvw/seg/$s.log 2>&1 </dev/null; ffmpeg -nostdin -v error -y -framerate 15 -start_number $s0 -i /tmp/hv/%03d.png -frames:v $n -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -qp 6 -preset fast /tmp/hvw/seg/$s.mp4; rm -f /tmp/hv/*.png; echo $s $n$names; done < /tmp/hvw/g2.txt
