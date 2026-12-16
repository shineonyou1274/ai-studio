#!/usr/bin/env python3
"""훅 시험 굽기 — 층(낱말 블록)이 하나씩 떨어져 쌓여 백화점이 되고 간판이 꽂힌다"""
import glob, os, re, sys, math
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
from core import film, dim3d   # noqa: E402
from PIL import Image, ImageDraw
import numpy as np
from core.ease import seg      # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
F = film.Film(kit='팝', finish={}, inside=True)

T0, STEP, FALL = 0.9, 0.42, 0.42          # 첫 층 떨어지는 때 · 층 사이 · 떨어지는 길이
def order(p):
    cy = float(max(r[:, 1].mean() for r in p.rings))
    if cy < 640: return 6                 # 간판(맨 마지막)
    return int(round((1350 - cy) / 130))  # 0 = 맨 아래층
def stack(i, p, lt):                      # 손 코드: dim3d.fall 은 글자 순서로만 떨어져 층 단위(상자 + 글 한 덩어리)를 못 묶음
    k = order(p); s = T0 + k * STEP + (0.25 if k == 6 else 0)
    u = seg(lt, s, s + FALL)
    if u < 1: return (0, -1500 * (1 - u * u), 0, 0, 0, (0.12 if k % 2 else -0.12) * (1 - u))
    q = lt - (s + FALL)
    return (0, -abs(math.sin(q * 10.0)) * 46 * math.exp(-q * 6.0), 0, 0, 0, 0)
LAND = [T0 + k * STEP + FALL + (0.25 if k == 6 else 0) for k in range(7)]
names = ['간판', '간판 글'] + [n for i in range(1, 7) for n in (f'층 {i}', f'층 글 {i}')]
END = LAND[-1] + 1.5
FL = dim3d.Flow(F, '훅', names, t3d=(0.0, END), depth={**{f'층 {i}': 300 for i in range(1, 7)}, **{f'층 글 {i}': 316 for i in range(1, 7)}, '간판': 280, '간판 글': 126},
                cam=[(0.0, dict(yaw=-0.40, pitch=-0.34, zoom=1.06)), (LAND[5], dict(yaw=0.30, pitch=-0.12, zoom=0.98)),
                     (LAND[6] + 0.15, dict(yaw=0.36, pitch=0.10)), (END, dict(yaw=0.0, pitch=0.0, zoom=1.0, ease='back'))],
                move=stack, pre='hide', split='word', shadow=0.45, floor=1412, land=0.5, grow=0.01, rim=0.0)
_setup0 = FL._setup
def _setup():                              # 층 글자를 상자 앞면 위에 얇게 돋게(같은 깊이면 상자 뒤로 가려짐)
    first = not FL.C; _setup0()
    if first:
        for n, vs in FL.C['var'].items():
            if '글' in n:
                for _, ps in vs:
                    for p in ps: p.z0 = -18; p.depth = 18
FL._setup = _setup

_rng = np.random.default_rng(11); BUB = [(_rng.uniform(0, 1080), _rng.uniform(0, 2200), _rng.uniform(8, 30), _rng.uniform(150, 420), _rng.uniform(0, 6.28)) for _ in range(46)]
def bubbles(img, lt):                      # 손 코드: 탄산 방울이 아래에서 위로(엔진 fall 은 아래로만)
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x, y, r, v, ph in BUB:
        yy = (y - v * lt) % 2200 - 140; xx = x + math.sin(lt * 2.2 + ph) * 14
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(255, 255, 255, 120), width=3, fill=(255, 255, 255, 26))
        d.ellipse((xx - r * .45, yy - r * .55, xx - r * .15, yy - r * .25), fill=(255, 255, 255, 150))
    return Image.alpha_composite(img.convert('RGBA'), ov).convert(img.mode)
F.scene('Hook.dc.html', END + 1.4, draw=bubbles, name='훅', level=3, kick='층이 쌓여 백화점', hand='층 단위로 묶어 떨어뜨리기 — dim3d.fall 은 글자 순서만',
        steps=[('없는 게', 'pop', 0.10, 0.28, {'sfx': 'enter'}), ('없는', 'pop', 0.48, 0.28, {'sfx': 'enter'}), ('바닥', 'fade', 0.0, 0.3)]
              + FL.steps(END + 1.4, hits=[(t, 'impact') for t in LAND]))
F.read('훅', '간판 글', END)
F.run(globals(), os.path.join(HERE, 'out', 'hook.mp4'))
