#!/bin/bash
# $1 video, $2 cover, $3 out
set -e
V=$1; C=$2; O=$3
hasa=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$V" | head -1)
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
if [ -n "$hasa" ]; then
ffmpeg -v error -y -i "$V" -loop 1 -t 0.7 -i "$C" -f lavfi -t 0.7 -i anullsrc=r=48000:cl=stereo \
 -filter_complex "[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[v0];[1:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[v1];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[v0][a0][v1][2:a]concat=n=2:v=1:a=1[v][a]" \
 -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 24 -maxrate 3500k -bufsize 7000k -c:a aac -b:a 128k -movflags +faststart "$O"
else
ffmpeg -v error -y -i "$V" -loop 1 -t 0.7 -i "$C" -filter_complex "[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[v0];[1:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[v1];[v0][v1]concat=n=2:v=1[v]" -map "[v]" -c:v libx264 -preset veryfast -crf 24 -maxrate 3500k -bufsize 7000k -movflags +faststart "$O"
fi
echo "$O $(du -m "$O"|cut -f1)MB orig=${D}s"
