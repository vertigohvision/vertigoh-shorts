#!/usr/bin/env bash
# Lay a music bed under a finished draft: voice untouched, music from SONG_IN seconds,
# set GAP LU below the voice's loudness and ducked lightly while Kai talks.
# Usage: mix_music.sh DRAFT.mp4 SONG.wav OUT.mp4 [SONG_IN=12] [GAP=9]
#   GAP: LU the music sits under the voice before ducking. Kai's floor is 6-10 dB under the voice
#   (v9 notes, 12/09); GAP 9 + the duck measured -26.7 LUFS music vs -14.9 voice (~12 dB) on v10b.
set -euo pipefail
draft=$1 song=$2 out=$3 song_in=${4:-12} gap=${5:-9}
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$draft")
lufs() { ffmpeg -hide_banner -nostats "$@" -af ebur128 -f null - 2>&1 | awk '/Summary/{s=1} s&&/I:/{print $2; exit}'; }
vI=$(lufs -i "$draft")
mI=$(lufs -ss "$song_in" -t "$dur" -i "$song")
g=$(python3 -c "print(round($vI - $gap - $mI, 2))")
echo "voice $vI LUFS, music $mI LUFS -> music gain ${g} dB"
ffmpeg -hide_banner -loglevel error -y -i "$draft" -ss "$song_in" -t "$dur" -i "$song" -filter_complex \
 "[0:a]aresample=48000,asplit[v][sc];[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=${g}dB,afade=t=out:st=$(python3 -c "print($dur-1.2)"):d=1.2[m];\
  [sc]aformat=channel_layouts=stereo[scs];[m][scs]sidechaincompress=threshold=0.1:ratio=2:attack=20:release=350[md];\
  [v]aformat=channel_layouts=stereo[vs];[vs][md]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart -t "$dur" "$out"
echo "mixed -> $out ($(lufs -i "$out") LUFS)"
