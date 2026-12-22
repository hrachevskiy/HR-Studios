O=/home/claude/hr-studios/lastmile-v2/assets/film
for n in "$@"; do g=48; [ $n = day ] && g=12
ffmpeg -loglevel error -y -framerate 24 -i film/$n/%04d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 23 -maxrate 9M -bufsize 14M -g $g -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -an $O/$n.mp4
ffmpeg -loglevel error -y -i film/$n/0000.jpg -q:v 3 $O/$n.jpg; done; ls -la $O | awk '{print $5,$9}'
