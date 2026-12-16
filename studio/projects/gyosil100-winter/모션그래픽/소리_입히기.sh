#!/bin/bash
# 구운 화면 + 엔진 효과음(배경음 0) + 받은 노래 51.20 ~ 80.34초(후렴 13마디)
cd "$(dirname "$0")"
ffmpeg -v error -y -i out/gyosil100_winter.mp4 -ss 51.20 -t 29.14 -i 재료/song.m4a \
  -filter_complex "[1:a]afade=t=in:d=0.15,afade=t=out:st=28.2:d=0.9,volume=0.9[m];[0:a]volume=1.6[s];[m][s]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest out/교실백점_겨울_크리스마스판_v2.mp4 && echo 완성
