#!/bin/bash
# 구운 화면 + 엔진 효과음(배경음 0) → ① 노래 없는 판(효과음만) ② 받은 노래 51.20 ~ 80.34초를 깐 판
# 쓰기: bash 소리_입히기.sh [_모집|_진행]   (먼저 END=_모집 python3 scenes.py --bake)
cd "$(dirname "$0")"; E="$1"; N="${E:-_예고}"
ffmpeg -v error -y -i "out/gyosil100_winter$E.mp4" -af "volume=2.2,alimiter=limit=0.9" -c:v copy -c:a aac -b:a 192k "out/교실백점_겨울${N}_효과음만.mp4" && echo "효과음만 완성"
ffmpeg -v error -y -i "out/gyosil100_winter$E.mp4" -ss 51.20 -t 29.14 -i 재료/song.m4a \
  -filter_complex "[1:a]afade=t=in:d=0.15,afade=t=out:st=28.2:d=0.9,volume=0.9[m];[0:a]volume=1.6[s];[m][s]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest "out/교실백점_겨울${N}_노래.mp4" && echo "노래판 완성"
