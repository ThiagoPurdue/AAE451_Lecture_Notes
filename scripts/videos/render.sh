#!/bin/bash
# Render the opening animation of the About page (15 s) and put it in quickcheck/.
#
#   scripts/videos/render.sh <media folder outside OneDrive>
#
# Needs Manim Community 0.18 (with LaTeX) and ffmpeg; on the instructor's computer both are in
# /opt/homebrew/bin. The script copies intro_video.py to the media folder and renders it there, so
# Manim writes nothing inside the book. It renders at 1920 x 1080 and 30 frames per second, stops
# unless the video has exactly 450 frames (15.000 s), copies it to quickcheck/intro-video.mp4 (with a title
# tag, ready for streaming) and saves its last frame as quickcheck/intro-video-poster.png.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
BOOK=$(cd "$HERE/../.." && pwd)
MEDIA=${1:?give a media folder outside OneDrive}
case "$MEDIA" in *OneDrive*|*CloudStorage*) echo "the media folder must be outside OneDrive"; exit 1;; esac
export PATH=/opt/homebrew/bin:/Library/TeX/texbin:$PATH PYTHONDONTWRITEBYTECODE=1
mkdir -p "$MEDIA/src"
cp "$HERE/intro_video.py" "$MEDIA/src/"
cd "$MEDIA/src"
manim render -r 1920,1080 --fps 30 --media_dir "$MEDIA/media" -o final intro_video.py CourseIntro > "$MEDIA/render.log" 2>&1 \
  || { tail -20 "$MEDIA/render.log"; exit 1; }
mp4="$MEDIA/media/videos/intro_video/1080p30/final.mp4"
frames=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$mp4")
[ "$frames" = "450" ] || { echo "$frames frames, not 450"; exit 1; }
ffmpeg -v error -y -i "$mp4" -c copy -movflags +faststart \
  -metadata title="AAE 451 Lecture Notes: opening animation" "$BOOK/quickcheck/intro-video.mp4"
ffmpeg -v error -y -sseof -0.1 -i "$mp4" -frames:v 1 "$BOOK/quickcheck/intro-video-poster.png"
echo "450 frames, copied to quickcheck/intro-video.mp4 and intro-video-poster.png"
