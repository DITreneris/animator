set -eu
mkdir -p out
if [ "${KEEP_AUDIO:-0}" = "0" ]; then python3 sound.py; fi
node render.cjs
cmp out/0.png out/449.png
ffmpeg -v error -y -framerate 30 -i out/%d.png -i booth.wav -af 'acompressor=threshold=0.135:ratio=3:attack=3:release=100:makeup=1.6,loudnorm=I=-14.3:TP=-1.6:LRA=8' -ar 48000 -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart Hoodyz_Photo_Booth_v6.mp4
ffmpeg -v error -y -i Hoodyz_Photo_Booth_v6.mp4 -i effects.wav -map 0:v -map 1:a -c:v copy -af 'acompressor=threshold=0.105:ratio=3:attack=3:release=100:makeup=1.6,loudnorm=I=-16:TP=-1.6:LRA=8' -ar 48000 -c:a aac -b:a 160k -movflags +faststart Hoodyz_Photo_Booth_v6_No_Voice.mp4
