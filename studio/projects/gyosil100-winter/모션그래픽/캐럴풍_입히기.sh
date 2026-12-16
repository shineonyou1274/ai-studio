#!/bin/bash
# 캐럴풍 배경음 시험 — 엔진이 영상 박(107.67bpm)에 맞춰 작곡한 곡 + 박마다 썰매 종(코드로 만든 소리)
# 쓰기: bash 캐럴풍_입히기.sh 동화 [_모집|_진행]     (장르 = 동화 · 경쾌 팝 · 어쿠스틱 …  ·  먼저 그 판을 --bake)
cd "$(dirname "$0")"; G="$1"; E="$2"; N="${E:-_예고}"
END="$E" BGM="$G" python3 scenes.py --rebgm "$G" --seed "${SEED:-1225}" | tail -1
SRC=$(ls -t out/gyosil100_winter${E}_새배경음*.mp4 | head -1)
python3 - <<'P'
import numpy as np, wave, re
SR = 44100; s = open('scenes.py').read()
BT = [float(x) - 51.2 for x in re.search(r'for b in \(([^)]*)\)', s).group(1).split(',')]
n = int(29.14 * SR); out = np.zeros(n, np.float32); rng = np.random.default_rng(7)
def jingle(g):
    L = int(0.16 * SR); t = np.arange(L) / SR; x = np.zeros(L)
    for f in rng.uniform(2600, 7200, 9): x += np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * rng.uniform(22, 40))
    return ((x + rng.normal(0, 0.5, L) * np.exp(-t * 60)) / 9 * g).astype(np.float32)
for i, b in enumerate(BT[:-1]):
    for tt, g in ((b, 1.0 if i % 4 else 0.8), ((b + BT[i + 1]) / 2, 0.45)):      # 박마다 짤랑 · 반 박은 여리게 · 첫 박은 비움
        if tt < 0.5: continue
        a = int(tt * SR); j = jingle(g); e = min(n, a + len(j)); out[a:e] += j[:e - a]
out *= 0.5; out[-int(0.9 * SR):] *= np.linspace(1, 0, int(0.9 * SR))
w = wave.open('out/썰매종.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
P
ffmpeg -v error -y -i "$SRC" -i out/썰매종.wav -filter_complex "[1:a]volume=0.55[j];[0:a][j]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k "out/교실백점_겨울${N}_캐럴풍_${G// /}.mp4" && echo 완성
