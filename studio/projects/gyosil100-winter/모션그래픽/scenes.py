#!/usr/bin/env python3
"""2026 겨울방학 교실백점 — 모션그래픽 9:16 · 29.1초 · 받은 노래 51.20 ~ 80.34초(13마디)에 맞춤
작업 폴더에서:  python3 scenes.py --draft | --bake  →  bash 소리_입히기.sh"""
import glob, os, sys, math
def _find_skill():
    here = os.path.dirname(os.path.abspath(__file__))
    cand = [os.environ.get('MOTION_SKILL'), os.path.join(here, '_motion-studio')]
    cand += [os.path.join(r, 'motion-studio') for r in ('/mnt/skills/user', '/mnt/skills/private', '/mnt/skills/organization', '/mnt/skills/plugins')]
    cand += [os.path.expanduser('~/.claude/skills/motion-studio')]
    cand += sorted(glob.glob(os.path.expanduser('~/.claude/skills/synced/*/motion-studio')))
    cand += sorted(glob.glob(os.path.expanduser('~/.claude/plugins/synced/*/motion-studio/skills/motion-studio')))
    ok = [p for p in cand if p and os.path.isfile(os.path.join(p, 'scripts', 'core', 'explainer.py'))]
    if not ok: sys.exit('motion-studio 스킬 폴더를 못 찾았어요')
    return os.path.abspath(ok[0])
SKILL = _find_skill(); SKILL_VERSION = '0.30.4'
sys.path.insert(0, os.path.join(SKILL, 'scripts'))
from core import film, dim3d, moves   # noqa: E402
from core.ease import seg             # noqa: E402
from PIL import Image, ImageDraw
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
F = film.Film(kit='팝', finish={}, inside=True)

# ── 노래 박(곡 51.20초 = 영상 0초 · out/곡지도.json 에서) ──
SONG0 = 51.20
BT = [round(b - SONG0, 2) for b in (51.2, 51.78, 52.34, 52.9, 53.45, 54.03, 54.59, 55.15, 55.68, 56.24, 56.82, 57.38, 57.93, 58.49, 59.05, 59.61, 60.16, 60.74, 61.3, 61.86, 62.41, 63.0, 63.55, 64.11, 64.67, 65.22, 65.78, 66.34, 66.9, 67.45, 68.03, 68.59, 69.15, 69.71, 70.26, 70.82, 71.38, 71.96, 72.49, 73.07, 73.63, 74.19, 74.75, 75.3, 75.86, 76.42, 76.95, 77.56, 78.11, 78.67, 79.23, 79.74, 80.34)]
CUT = [BT[i] for i in (0, 12, 20, 28, 36, 44, 52)]          # 장면 경계 = 마디 줄(3 · 2 · 2 · 2 · 2 · 2 마디)
def bt(scene, n): return round(BT[[0, 12, 20, 28, 36, 44][scene] + n] - CUT[scene], 2)   # 그 장면 안 n번째 박의 시각
LEN = [round(CUT[i + 1] - CUT[i], 2) for i in range(6)]

# ── 눈 (손 코드: 엔진 fall 은 요소 흩날림용 — 화면 가득 눈 겹은 없음) ──
_rng = np.random.default_rng(24); SN = [(_rng.uniform(0, 1080), _rng.uniform(0, 2100), _rng.uniform(4, 13), _rng.uniform(90, 260), _rng.uniform(0, 6.28)) for _ in range(70)]
def snow(col):
    def fn(img, lt):
        ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for x, y, r, v, ph in SN:
            yy = (y + v * lt) % 2100 - 90; xx = x + math.sin(lt * 1.4 + ph) * 22
            d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=col + (int(70 + r * 10),))
        return Image.alpha_composite(img.convert('RGBA'), ov).convert(img.mode)
    return fn
WHITE, MINT = (255, 255, 255), (14, 107, 75)

# ── 1 훅: 선물 상자 층이 박마다 떨어져 쌓이고 후렴 첫 박에 간판 ──
FALL = 0.40
LANDS = [bt(0, n) for n in (2, 3, 4, 5, 6, 7)] + [bt(0, 8)]
def order(p):
    cy = float(max(r[:, 1].mean() for r in p.rings))
    return 6 if cy < 655 else int(round((1280 - cy) / 112))
def stack(i, p, lt):                      # 손 코드: 층 단위(상자 + 띠 + 글)로 묶어 떨어뜨리기 — dim3d.fall 은 물체 순서로만
    k = order(p); s = LANDS[k] - FALL; u = seg(lt, s, s + FALL)
    if u < 1: return (0, -1600 * (1 - u * u), 0, 0, 0, (0.14 if k % 2 else -0.14) * (1 - u))
    q = lt - LANDS[k]
    return (0, -abs(math.sin(q * 10.0)) * 44 * math.exp(-q * 6.0), 0, 0, 0, 0)
N1 = ['간판', '별', '간판 글'] + [n for i in range(1, 7) for n in (f'층 {i}', f'층 띠 {i}', f'층 글 {i}')]
END1 = bt(0, 10)
FL = dim3d.Flow(F, '훅', N1, t3d=(0.0, END1), depth={**{f'층 {i}': 300 for i in range(1, 7)}, '간판': 280, '별': 60}, 
                cam=[(0.0, dict(yaw=-0.40, pitch=-0.34, zoom=1.05)), (LANDS[5], dict(yaw=0.30, pitch=-0.12, zoom=0.98)),
                     (LANDS[6] + 0.15, dict(yaw=0.36, pitch=0.10)), (END1, dict(yaw=0.0, pitch=0.0, zoom=1.0, ease='back'))],
                move=stack, pre='hide', split='word', shadow=0.45, floor=1336, land=0.5, grow=0.01, rim=0.0)
_setup0 = FL._setup
def _setup():                              # 글자 · 띠를 상자 앞면 위에 얇게 돋운다(같은 깊이면 가려짐)
    first = not FL.C; _setup0()
    if first:
        for n, vs in FL.C['var'].items():
            if '글' in n or '띠' in n:
                for _, ps in vs:
                    for p in ps: p.z0 = -16 if '글' in n else -8; p.depth = 16 if '글' in n else 8
FL._setup = _setup
F.scene('S1.dc.html', LEN[0], name='훅', level=3, draw=snow(WHITE), kick='선물 상자 층이 쌓여 백화점', hand='층 단위로 묶어 떨어뜨리기 — dim3d.fall 은 물체 순서로만',
        steps=[('질문', 'pop', 0.05, 0.3), ('질문', 'out:fade', bt(0, 6), 0.3), ('바닥', 'fade', 0.0, 0.3),
               ('없는 게', 'pop', LANDS[6], 0.22), ('없는', 'pop', LANDS[6] + 0.28, 0.22), ('부제', 'up', bt(0, 10), 0.35)]
              + FL.steps(LEN[0], hits=[(t, 'impact') for t in LANDS]))

# ── 2 걱정: 걱정 쪽지가 박마다 선물 상자로 쏙 ──
box = ['선물 뚜껑', '선물 상자', '선물 띠', '상자 글']
F.scene('S2.dc.html', LEN[1], name='걱정', level=2, draw=snow(WHITE),
        steps=[('윗줄', 'pop', 0.05, 0.3), ([f'걱정 {i}' for i in range(1, 7)], 'pop', bt(1, 1), 0.25, {'stag': 0.09}),
               (box, 'drop_in', bt(1, 2), 0.5, {'group': True})]
              + [(f'걱정 {i}', 'fly', round(bt(1, 4) + (i - 1) * 0.14, 2), 0.38, {'to': '선물 상자', 'shrink': 0.08}) for i in range(1, 7)]
              + [(box, 'pulse', bt(1, 6), 0.35, {'group': True}), ('아랫줄', 'pop', bt(1, 6), 0.3)])

# ── 3 강좌 112개 ──
F.scene('S3.dc.html', LEN[2], name='112', level=3, draw=snow(WHITE),
        steps=[('강좌', 'pop', 0.05, 0.25), ('숫자', 'count', 0.1, bt(2, 2) - 0.1, {'frm': 0, 'slam': True}), ('개', 'pop', bt(2, 2), 0.25)]
              + [s for i in range(1, 7) for s in ((f'분야 {i}', 'fade', round(bt(2, 3) + (i - 1) * 0.28, 2), 0.2),
                                                  (f'막대 {i}', 'wipe', round(bt(2, 3) + (i - 1) * 0.28, 2), 0.3),
                                                  (f'개수 {i}', 'pop', round(bt(2, 3) + (i - 1) * 0.28 + 0.22, 2), 0.2))])

# ── 4 부담은 내려놓고 ──
F.scene('S4.dc.html', LEN[3], name='부담', level=2, draw=snow(MINT),
        steps=[('윗말', 'drop_in', 0.02, 0.45), ('큰말 1', 'pop', bt(3, 1), 0.28), ('큰말 2', 'pop', bt(3, 2), 0.28),
               ('아랫말', 'up', bt(3, 4), 0.35), ('큰말 2', 'pulse', bt(3, 6), 0.35)])

# ── 5 집에서 · 기간 ──
F.scene('S5.dc.html', LEN[4], name='기간', level=2, draw=snow(WHITE),
        steps=[('집 줄 1', 'up', 0.05, 0.3), ('집 줄 2', 'pop', bt(4, 1), 0.28), ('기간 제목', 'fade', bt(4, 3), 0.3),
               (['점 1', '날짜 1', '개강'], 'pop', bt(4, 4), 0.25, {'stag': 0.08}), ('기간 줄', 'wipe', bt(4, 4) + 0.1, bt(4, 6) - bt(4, 4) - 0.1),
               (['점 2', '날짜 2', '마무리'], 'pop', bt(4, 6), 0.25, {'stag': 0.08})])

# ── 6 등록 오픈 · 끝 화면 ──
F.scene('S6.dc.html', LEN[5], name='끝', level=3, draw=snow(WHITE),
        steps=[(['딱지 판', '딱지 날짜', '딱지 글'], 'fade', 0.0, 0.15)]
              + [(n, 'custom', 0.0, LEN[5], {'fn': moves.swing((470, 230), 0.05, amp=14, freq=0.9, decay=1.1, kick=1.57, strings=([(0.12, 0.0), (0.88, 0.0)] if n == '딱지 판' else []))}) for n in ('딱지 판', '딱지 날짜', '딱지 글')]
              + [
               ('할인', 'pop', bt(5, 2), 0.28), ('응원', 'up', bt(5, 4), 0.3), ('끝 이름', 'pop', bt(5, 5), 0.28), ('끝 꼬리', 'fade', bt(5, 6), 0.3)])
for n in ('걱정', '112', '부담', '기간', '끝'): F.edit(n, 'cut', 0.0)
F.read('훅', '간판 글', END1)
F.run(globals(), os.path.join(HERE, 'out', 'gyosil100_winter.mp4'))
