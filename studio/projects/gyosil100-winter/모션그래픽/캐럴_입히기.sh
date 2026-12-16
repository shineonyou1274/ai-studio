#!/bin/bash
# 구운 화면 + 엔진 효과음 + 받은 캐럴(재료/carol.mp3) — 처음 4마디를 한 번 더 이어 20마디(scenes.py BT 와 같은 자리 6.78초 / 0.789초)
cd "$(dirname "$0")"; E="$1"; N="${E:-_예고}"
ffmpeg -v error -y -i "out/gyosil100_winter$E.mp4" -i 재료/carol.mp3 -filter_complex \
 "[1:a]atrim=0:6.8,asetpts=PTS-STARTPTS[a1];[1:a]atrim=0.769,asetpts=PTS-STARTPTS[a2];[a1][a2]acrossfade=d=0.04:c1=tri:c2=tri,volume=${MUSIC:-0.7}[m];[0:a]volume=${SFX:-1.5}[s];[m][s]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest "out/교실백점_겨울${N}_캐럴.mp4" && echo 완성
