#!/bin/bash
# 구운 화면에 받은 노래(51.20 ~ 80.34초)를 입힌다 — 재료/song.m4a 가 있어야 한다
cd "$(dirname "$0")"
ffmpeg -v error -y -i out/_silent.mp4 -ss 51.20 -t 29.14 -i 재료/song.m4a -filter_complex "[1:a]afade=t=in:d=0.15,afade=t=out:st=28.2:d=0.9[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest out/교실백점_겨울_크리스마스판.mp4 && echo 완성
