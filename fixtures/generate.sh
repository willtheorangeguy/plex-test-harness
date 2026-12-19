set -eu
cd /media

f='Movies/Amber Orbit (2021)/Amber Orbit (2021).mp4'
mkdir -p "$(dirname "$f")"
if [ ! -s "$f" ]; then
 ffmpeg -loglevel error -f lavfi -i sine=frequency=440:duration=12 -f lavfi -i testsrc2=size=320x180:rate=24:duration=12 -c:v libx264 -preset ultrafast -c:a aac "$f"
fi
ffprobe -v error -show_streams -show_chapters "$f" >/dev/null
f='Movies/Silver Vale (2022)/Silver Vale (2022).mp4'
mkdir -p "$(dirname "$f")"
if [ ! -s "$f" ]; then
 ffmpeg -loglevel error -f lavfi -i sine=frequency=540:duration=12 -f lavfi -i testsrc2=size=320x180:rate=24:duration=12 -c:v libx264 -preset ultrafast -c:a aac "$f"
fi
ffprobe -v error -show_streams -show_chapters "$f" >/dev/null
