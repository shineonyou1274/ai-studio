#!/usr/bin/env python3
"""2026 겨울방학 교실백점 — 모션그래픽 9:16 · 31.6초 · 받은 캐럴(재료/carol.mp3)을 20마디로 늘려 박에 맞춤
작업 폴더에서:  python3 scenes.py --draft | --bake  →  bash 캐럴_입히기.sh"""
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
from core import film, dim3d, moves, fx, motion   # noqa: E402
from core.ease import seg             # noqa: E402
from PIL import Image, ImageDraw
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
F = film.Film(kit='팝', finish={}, inside=True)

# ── 노래 박(곡 51.20초 = 영상 0초 · out/곡지도.json 에서) ──
# 받은 캐럴(재료/carol.mp3 · 161.5bpm · 8마디 악구 ×2)을 20마디로 늘림: 처음 4마디를 한 번 더(0 ~ 6.78초 + 0.789초 ~ 끝) — 캐럴_입히기.sh 가 같은 자리에서 이음
BT = [0.395, 0.789, 1.161, 1.533, 1.904, 2.276, 2.647, 3.019, 3.39, 3.785, 4.156, 4.528, 4.899, 5.271, 5.642, 6.014, 6.385, 6.78, 7.152, 7.524, 7.895, 8.267, 8.638, 9.01, 9.381, 9.776, 10.147, 10.519, 10.89, 11.262, 11.633, 12.005, 12.376, 12.771, 13.143, 13.514, 13.886, 14.257, 14.629, 15.0, 15.372, 15.767, 16.138, 16.51, 16.881, 17.253, 17.624, 18.019, 18.39, 18.762, 19.133, 19.505, 19.877, 20.271, 20.643, 21.014, 21.386, 21.757, 22.129, 22.5, 22.895, 23.267, 23.638, 24.01, 24.381, 24.753, 25.124, 25.519, 25.891, 26.262, 26.634, 27.005, 27.377, 27.771, 28.143, 28.514, 28.886, 29.257, 29.629, 30.024, 30.395, 30.767]   # 영상 시각의 박 · BT[0] = 못갖춘 박 · BT[1] = 첫 마디
BASE = [1 + 4 * j for j in (0, 4, 7, 11, 14, 17)]             # 장면 첫 박(마디 4 · 3 · 4 · 3 · 3 · 3) · 마지막 쾅 = BT[81]
DUR_ALL = round(BT[81] + 0.85, 2)                             # 마지막 쾅의 울림까지
CUT = [0.0] + [BT[i] for i in BASE[1:]] + [DUR_ALL]
XF = [0.0, 0.56, 0.56, 0.44, 0.44, 0.5]                     # 들어오는 전환 길이 — 경계(마디 줄)가 전환 한가운데
def nb(scene, n): return round(BT[BASE[scene] + n] - CUT[scene] + XF[scene] / 2, 2)   # 그 장면 안 n번째 박(0.37초)의 시각(장면 안 0초 = 전환 시작)
def bt(scene, n): return nb(scene, 12 if (scene, n) == (5, 7) else int(n * 1.5 + 0.5))  # 옛 박(0.56초)으로 짠 동작 → 새 박 위로(1 → 2 · 2 → 3 · 3 → 5 · 4 → 6 · 5 → 8 · 6 → 9) · 끝 이름 착 = 마지막 쾅
LEN = [round(CUT[i + 1] - CUT[i], 2) for i in range(6)]
RED, GREEN, SNOW = (196, 32, 44), (14, 107, 75), (244, 248, 245)

# ── 눈 (손 코드: 엔진 fall 은 요소 흩날림용 — 화면 가득 눈 겹은 없음) · 먼 눈(작고 느림) · 가운데 · 가까운 눈(크고 빠르고 흐림) 세 겹 · 영상 시각으로 흘러 컷에서도 이어짐 ──
from PIL import ImageFilter
_rng = np.random.default_rng(24)
def _layer(n, r0, r1, v0, v1): return [(_rng.uniform(-80, 1160), _rng.uniform(0, 2100), _rng.uniform(r0, r1), _rng.uniform(v0, v1), _rng.uniform(0, 6.28)) for _ in range(n)]
SN = [(_layer(90, 2, 5, 60, 110), 150, 0, 14), (_layer(55, 5, 10, 130, 210), 200, 0, 26), (_layer(14, 16, 30, 300, 430), 120, 5, 44)]   # (눈송이, 진하기, 흐림, 좌우 흔들)
def snow(col, k):
    off = CUT[k] - XF[k] / 2
    def fn(img, lt):
        t = lt + off; out = img.convert('RGBA')
        for flakes, al, blur, sway in SN:
            ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            for x, y, r, v, ph in flakes:
                yy = (y + v * t) % 2100 - 90; xx = x + math.sin(t * 1.1 + ph) * sway + t * v * 0.12 - 60     # 바람 — 오른쪽으로 비스듬히
                d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=col + (al,))
            if blur: ov = ov.filter(ImageFilter.GaussianBlur(blur))
            out = Image.alpha_composite(out, ov)
        return out.convert(img.mode)
    return fn
WHITE, MINT = (255, 255, 255), (14, 107, 75)

# ── 도장 쾅 (손 코드: 엔진 등장에 크게 → 꽂힘이 없음 · label.slam 은 이름표용) — 크게 · 비스듬히 있다가 탁 꽂히고 살짝 눌렸다 제 모양 ──
def stamp(t0, d=0.2, big=2.4, tilt=-8.0):
    def fn(img, e, k, lt):
        if lt < t0: return img
        u = min(1.0, (lt - t0) / d); q = lt - t0 - d
        sc = 1 + (big - 1) * (1 - u) ** 3 if u < 1 else 1 - 0.07 * math.exp(-q * 16) * math.cos(q * 34)
        return motion.put(img, e, s=sc, alpha=min(1.0, u * 2.5), rot=tilt * (1 - u) ** 2)
    return fn
def ST(name, t, k, d=0.2): return (name, 'custom', 0.0, LEN[k] + 0.4, {'fn': stamp(t, d)})   # 닿는 때 = t + d

# ── 1 훅: 선물 상자 층이 박마다 떨어져 쌓이고 후렴 첫 박에 간판 쾅 ──
FALL = 0.36
LANDS = [nb(0, n) for n in (0, 2, 4, 6, 8, 10)] + [nb(0, 12)]     # 두 박마다 한 층 · 넷째 마디 첫 박에 간판
def order(p):
    cy = float(max(r[:, 1].mean() for r in p.rings))
    return 6 if cy < 655 else int(round((1280 - cy) / 112))
def stack(i, p, lt):                      # 손 코드: 층 단위(상자 + 띠 + 글)로 묶어 떨어뜨리기 — dim3d.fall 은 물체 순서로만
    k = order(p); s = LANDS[k] - FALL; u = seg(lt, s, s + FALL)
    if u < 1: return (0, -1600 * (1 - u * u), 0, 0, 0, (0.14 if k % 2 else -0.14) * (1 - u))
    q = lt - LANDS[k]
    return (0, -abs(math.sin(q * 10.0)) * 44 * math.exp(-q * 6.0), 0, 0, 0, 0)
N1 = ['간판', '별', '간판 글'] + [n for i in range(1, 7) for n in (f'층 {i}', f'층 띠 {i}', f'층 번글 {i}', f'층 글 {i}')]
END1 = nb(0, 14)
FL = dim3d.Flow(F, '훅', N1, t3d=(0.0, END1), depth={**{f'층 {i}': 300 for i in range(1, 7)}, '간판': 280, '별': 60},
                cam=[(0.0, dict(yaw=-0.40, pitch=-0.34, zoom=1.05)), (LANDS[5], dict(yaw=0.30, pitch=-0.12, zoom=0.98)),
                     (LANDS[6] + 0.15, dict(yaw=0.36, pitch=0.10)), (END1, dict(yaw=0.0, pitch=0.0, zoom=1.0, ease='back'))],
                move=stack, pre='hide', split='word', shadow=0.45, floor=1336, land=0.5, grow=0.01, rim=0.0)
def lift(FLOW):                            # 글자 · 띠를 상자 앞면 위에 얇게 돋운다(같은 깊이면 가려짐)
    s0 = FLOW._setup
    def _setup():
        first = not FLOW.C; s0()
        if first:
            for n, vs in FLOW.C['var'].items():
                if '글' in n or '띠' in n:
                    for _, ps in vs:
                        for p in ps: p.z0 = -16 if '글' in n else -8; p.depth = 16 if '글' in n else 8
    FLOW._setup = _setup
lift(FL)
F.scene('S1.dc.html', LEN[0], name='훅', level=3, draw=snow(WHITE, 0), kick='선물 상자 층이 쌓여 백화점', hand='층 단위로 묶어 떨어뜨리기 — dim3d.fall 은 물체 순서로만',
        post=fx.chain(fx.slam(LANDS[6], flash=0.35, punch=0.07, ring=(470, 560), ring_col=(242, 193, 78)), lambda img, lt: fx.shake(img, lt, LANDS, RED, amp=11, dur=0.22)),
        steps=[('질문', 'pop', 0.05, 0.3), ('질문', 'out:fade', nb(0, 9), 0.3), ('바닥', 'fade', 0.0, 0.3),
               ST('없는 게', LANDS[6] + 0.1, 0, 0.22), ST('없는', LANDS[6] + 0.38, 0, 0.22), ('부제', 'up', nb(0, 8), 0.3)]
              + FL.steps(LEN[0], hits=[(t, 'impact') for t in LANDS]))

# ── 2 걱정: 간판 속으로 빨려 들어와 · 걱정 쪽지가 박마다 선물 상자로 쏙 ──
box = ['선물 뚜껑', '선물 상자', '선물 띠', '상자 글']
F.scene('S2.dc.html', LEN[1], name='걱정', level=2, hand='도장 쾅(크게 → 꽂힘) — 엔진 등장에 없음(stamp · slam 찾아봄 · label.slam 은 이름표용)', draw=snow(WHITE, 1),
        post=lambda img, lt: fx.shake(img, lt, [round(bt(1, 4) + 0.2 + i * 0.12 + 0.34, 2) for i in range(6)], GREEN, amp=6, dur=0.12),
        steps=[('윗줄', 'pop', bt(1, 0) - 0.1, 0.3), ([f'걱정 {i}' for i in range(1, 7)], 'pop', bt(1, 0) + 0.2, 0.22, {'stag': 0.06}),
               (box, 'drop_in', bt(1, 2), 0.5, {'group': True})]
              + [(f'걱정 {i}', 'fly', round(bt(1, 4) + 0.2 + (i - 1) * 0.12, 2), 0.36, {'to': '선물 상자', 'shrink': 0.08}) for i in range(1, 7)]
              + [(box, 'pulse', bt(1, 6), 0.35, {'group': True}), ST('아랫줄', bt(1, 6) - 0.2, 1, 0.2)])

# ── 3 강좌 112개: 선물 상자 속으로 들어와 · 1 → 112 세어져 박에 쾅 ──
T112 = bt(2, 3)
B3 = T112 + 0.34
F.scene('S3.dc.html', LEN[2], name='112', level=3, hand='도장 쾅(크게 → 꽂힘) — 엔진 등장에 없음(stamp · slam 찾아봄 · label.slam 은 이름표용)', draw=snow(WHITE, 2),
        post=fx.chain(fx.slam(T112, flash=0.4, punch=0.08, ring=(360, 580)), lambda img, lt: fx.shake(img, lt, T112, RED, amp=18)),
        steps=[('강좌', 'pop', bt(2, 0) - 0.1, 0.25), ('숫자', 'count', bt(2, 0), T112 - bt(2, 0), {'frm': 1, 'slam': True}), ST('개', T112 + 0.06, 2, 0.2)]
              + [s for i in range(1, 7) for s in ((f'분야 {i}', 'fade', round(B3 + (i - 1) * 0.2, 2), 0.18),
                                                  (f'막대 {i}', 'wipe', round(B3 + (i - 1) * 0.2, 2), 0.25),
                                                  (f'개수 {i}', 'pop', round(B3 + (i - 1) * 0.2 + 0.14, 2), 0.16))])
F.ticks('112', lambda t: 1 + 111 * seg(t, bt(2, 0), T112) ** 0.6, bt(2, 0), T112, g=0.25, step=8)

# ── 4 부담은 내려놓고: 글자가 하나씩 입체로 떨어져 쌓이고 · "괜찮아요" 도장 쾅 ──
T4 = nb(3, 4)
K4 = dim3d.Flow(F, '부담', ['큰말 1'], t3d=(0.0, nb(3, 3) + 0.2), depth=90,
                cam=[(0.0, dict(yaw=0.34, pitch=-0.22, zoom=1.04)), (nb(3, 3) + 0.2, dict(yaw=0.0, pitch=0.0, zoom=1.0))],
                move=dim3d.fall(bt(3, 0) + 0.1, step=0.075, drop=760, dur=0.34, spin=0.4), pre='hide', split='glyph', shadow=0.25, land=0.3, grow=0.01, rim=0.0)
F.scene('S4.dc.html', LEN[3], name='부담', level=2, hand='도장 쾅(크게 → 꽂힘) — 엔진 등장에 없음(stamp · slam 찾아봄 · label.slam 은 이름표용)', draw=snow(MINT, 3),
        post=fx.chain(fx.slam(T4, flash=0.3, punch=0.07, ring=(470, 795), ring_col=(196, 32, 44)), lambda img, lt: fx.shake(img, lt, T4, SNOW, amp=20)),
        steps=[('윗말', 'drop_in', bt(3, 0) - 0.2, 0.4), ST('큰말 2', T4 - 0.2, 3, 0.2), ('아랫말', 'up', T4 + 0.4, 0.3)]
              + K4.steps(LEN[3]))
F.sfx('부담', T4, 'stamp', 0.8, hit=True)
F.sfx('걱정', bt(1, 6), 'stamp', 0.6, hit=True); F.sfx('112', T112 + 0.26, 'stamp', 0.5, hit=True)
F.sfx('훅', LANDS[6] + 0.58, 'stamp', 0.35, hit=True)

# ── 5 집에서 · 기간: 날짜 줄을 따라 옆으로 훑기 ──
F.scene('S5.dc.html', LEN[4], name='기간', level=2, hand='도장 쾅(크게 → 꽂힘) — 엔진 등장에 없음(stamp · slam 찾아봄 · label.slam 은 이름표용)', draw=snow(WHITE, 4),
        cam=[(0.0, (0, 0, 1080, 1920)), (bt(4, 2), (0, 0, 1080, 1920)), (nb(4, 4) + 0.1, (0, 280, 820, 1458), '부드럽게'), (nb(4, 7) + 0.1, (60, 280, 820, 1458), '부드럽게'), (bt(4, 6) + 0.3, (0, 0, 1080, 1920), '부드럽게'), (LEN[4] + 0.4, (0, 0, 1080, 1920))],
        steps=[('집 줄 1', 'up', bt(4, 0) - 0.1, 0.3), ST('집 줄 2', bt(4, 1) - 0.2, 4, 0.2), ('기간 제목', 'fade', bt(4, 2), 0.3),
               (['점 1', '날짜 1', '개강'], 'pop', nb(4, 4), 0.25, {'stag': 0.08}), ('기간 줄', 'wipe', nb(4, 4) + 0.1, nb(4, 7) - nb(4, 4) - 0.1),
               (['점 2', '날짜 2', '마무리'], 'pop', nb(4, 7), 0.25, {'stag': 0.08})])

# ── 6 등록 오픈 · 끝 화면: 매달린 딱지 · 끝 이름은 선 → 면이 차오름 → 빛 띠 ──
E6 = dim3d.Flow(F, '끝', ['끝 이름'], t3d=(bt(5, 3), bt(5, 7)), depth=110,
                cam=[(bt(5, 3), dict(yaw=-0.38, pitch=-0.16, zoom=1.03)), (bt(5, 7), dict(yaw=0.0, pitch=0.0, zoom=1.0, ease='back'))],
                wire=(bt(5, 3), bt(5, 4) + 0.2), fill=(bt(5, 4) + 0.2, bt(5, 5) + 0.2), shine=(bt(5, 6), bt(5, 7)), pre='hide', split='glyph', land=0.4, grow=0.3, rim=0.0)
SW = lambda n: moves.swing((470, 230), XF[5] / 2, amp=14, freq=0.9, decay=1.1, kick=1.57, strings=([(0.12, 0.0), (0.88, 0.0)] if n == '딱지 판' else []))
END = os.environ.get('END', '')            # 끝 화면: '' 예고 · '_모집' · '_진행'
F.scene(f'S6{END}.dc.html', LEN[5] + 0.0, name='끝', level=3, hand='매달린 딱지 = moves.swing(SHP-06) · 도장 쾅은 엔진 등장에 없음', draw=snow(WHITE, 5),
        steps=[(n, 'custom', 0.0, LEN[5] + 0.3, {'fn': SW(n)}) for n in ('딱지 판', '딱지 날짜', '딱지 글')]
              + [ST('할인', bt(5, 2) - 0.2, 5, 0.2), ('응원', 'up', bt(5, 3) - 0.2, 0.3), ('끝 꼬리', 'fade', bt(5, 5), 0.3)]
              + E6.steps(LEN[5], hits=[(bt(5, 7), 'done')]))

# ── 잇기: 끝없는 줌(간판 속 → 선물 상자 속) · 사선 가르기 · 밀어 올리기 · 상자 돌리기 ──
F.edit('걱정', 'zoom_cut', XF[1], into='간판')
F.edit('112', 'zoom_cut', XF[2], into='선물 상자')
F.edit('부담', 'slash_one', XF[3])
F.edit('기간', 'push', XF[4], dir='up')
F.edit('끝', 'cube', XF[5])
F.sfx('기간', bt(4, 1), 'stamp', 0.6, hit=True); F.sfx('끝', bt(5, 2), 'stamp', 0.6, hit=True)
for i in range(6): F.sfx('걱정', round(bt(1, 4) + 0.2 + i * 0.12 + 0.34, 2), 'tick', 0.3)
F.music(bgm_gain=0.0, bgm_fade=0, lufs=None)     # 엔진은 효과음만 — 배경음은 캐럴_입히기.sh 가 받은 캐럴을 깐다
F.accept('줄 붙음 훅 질문', '질문은 층이 쌓이기 전에 사라지고 그 자리에 "없는 게 없는"이 들어온다 — 함께 보이지 않음')
F.accept('겹쳐 보기 걱정', '걱정 쪽지가 선물 상자로 들어가 사라지는 것이 이 장면의 내용')
F.accept('겹쳐 보기 훅', '질문이 사라진 뒤 간판이 선다')
F.read('훅', '간판 글', END1)
F.run(globals(), os.path.join(HERE, 'out', f'gyosil100_winter{END}.mp4'))
