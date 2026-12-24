# 06_reference_enhance-prompts.md — 생성 직전 로드 (실행문·상수 라이브러리)

> 이미지·영상 생성 직전 이 파일을 로드해 해당 상수를 프롬프트에 주입한다. **VERBATIM — 요약·의역 금지.** 프롬프트는 모델 입력용이라 영어.
> 출처: AInspire 실행문 컬렉션(`materials.ainspire.co.kr — video-prompt-collection`)과 동본인 로컬 정본 `docs/19_image_look_enhancement_lock.md` · `docs/image_look_prompts_PASTE.md` · `a_look` 스킬. (API 게이트로 원격본 접근 불가 시 이 파일이 정본.)
> "teal-and-amber / brand-accent-colour"는 프로젝트 그레이드/브랜드 컬러로 치환. 룩이 약하면 같은 지시를 버전 올리며 더 세게 반복(v1→v2→v3 MAX).

---

## 어떤 상수를 언제 쓰나

| 상황 | 상수 |
|---|---|
| 인물 컷(전부) | `FILM_IMG_ENHANCE_PERSON` |
| 제품·오브제·메카·매크로 컷 | `FILM_IMG_ENHANCE_OBJECT` (+ 필요 시 `HUMANOID_BODY_LOCK`) |
| 영상화(i2v/t2v) 전부 | `FILM_VID_ENHANCE` (맨 앞 줄) |
| 세로형·자막 예정 컷 | + `SUBTITLE_SPACE` |
| 자막 CG 입히기(img2img) | `SUBTITLE_CG_EDIT` |
| 대량 디자인 배치 | + `DESIGN_DIVERGENCE` |
| 호출 직전 | `SELF_GREP` 0건 확인 |

---

## ① FILM_IMG_ENHANCE_PERSON — 인물 컷 (VERBATIM)

```text
A real frame from a premium TV commercial — never CGI / 3D-render / video-game / AI render. IDENTITY LOCK: exactly the SAME person as the FIRST reference (same face, age, hairstyle); do NOT generalize or beautify into a generic model. WARDROBE+HAIR LOCK: keep the exact signature outfit and hairstyle from the reference; identical garment, colour and hair in every shot. ANGLE: ABSOLUTELY NO front-facing, NO honest eye-level — never stare into the lens; use ONLY extreme LOW-ANGLE (camera near floor looking up, converging verticals), HIGH-ANGLE top-down, or DUTCH (20-40° canted roll) with a deliberately TILTED / skewed VANISHING POINT and converging diagonals; off-center composition. DEPTH: shot at ~f/1.2 — ULTRA-shallow depth of field (demai), razor-thin focus on the eyes, creamy anamorphic bokeh, clear FG/MG/BG layers. LIGHTING: warm MOTIVATED BACK-LIGHT / rim-light as the key, edge-lighting hair and shoulders, separating the subject from a deep background; window-blind light shafts; DEEP controlled shadows and true CRUSHED BLACKS (no milky/lifted blacks); NOT high-key, NOT flat, no blown highlights. GRADE: rich luscious teal-and-amber with golden warmth. SKIN: HYPER-DETAILED photoreal skin — visible pores, fine vellus peach-fuzz, subsurface scattering, natural micro-texture and subtle asymmetry; absolutely lifelike, never smooth/plastic/AI/wax. CAMERA/LENS: shot on ARRI Alexa with a vintage anamorphic lens, gentle filmic SOFTNESS — NOT clinical digital sharpness; heavy organic 35mm film grain (Vision3 500T), Black Pro-Mist halation bloom on highlights, anamorphic oval bokeh + horizontal flare, crushed blacks. Frame as a keyframe primed for dynamic video motion.
```

## ② FILM_IMG_ENHANCE_OBJECT — 제품/오브제/메카/매크로 컷 (VERBATIM)

```text
A real frame from a premium luxury TV commercial — never CGI / 3D-render / illustration. Material realism, NO people, NO faces, NO hands unless specified. ANGLE: NO front-facing, NO eye-level; ONLY extreme LOW-ANGLE (camera on the floor looking steeply UP, subject looms, converging verticals), extreme HIGH-ANGLE top-down, or DUTCH (20-40° roll); off-center artistic composition with negative space. LENS LOGIC: if wide-angle → visible BARREL DISTORTION (verticals bow, edges stretch); if telephoto → ULTRA-shallow f/1.2 depth, razor-thin focus, telephoto background compression, creamy bokeh (only a sliver sharp). LIGHTING: single hard sculpted BACKLIGHT / rim-light with black NEGATIVE FILL on the shadow side (one side into deep controlled shadow); gorgeous dramatic light, caustics and speculars; LOW-KEY only, never high-key, no blown highlights; the brand product is the single ACCENT-COLOUR pop. CAMERA/LENS: shot on ARRI Alexa 65 with a vintage anamorphic lens, gentle filmic softness — NOT clinical digital sharpness; heavy 35mm film grain (Vision3 500T +1 stop), Black Pro-Mist halation bloom, crushed blacks, high-contrast chiaroscuro. Compose as a keyframe primed for dynamic fast video motion (match-cut out-point built in).
```

> ⚠️ 저작권 입력 필터가 민감한 엔진/상황에서는 장비 실명("ARRI Alexa 65", "Black Pro-Mist")을 질감 서술로 치환한 완화판을 쓴다: `wide tonal latitude, soft highlight roll-off, filmic color science; fine 35mm-type grain, gentle halation` (→ `04` F27 트리거①).

## ③ FILM_VID_ENHANCE — 영상화(i2v) 공통, 맨 앞 줄 (VERBATIM)

```text
No background music. NO BGM. NO score. SFX only — a few subtle diegetic sounds; no musical bed whatsoever. The clip carries ONE deliberate camera move fit to the cut — slow push-in / dolly-back reveal / arc-orbit / macro plunge / rack-focus — plus a MATCH-CUT link to the adjacent cut. Keep the start image's look: dutch tilt, f1.2 shallow depth, teal-amber grade, crushed blacks, 35mm grain, Black Pro-Mist halation, gentle filmic softness (NOT clinical-sharp). Keep one clean area free of motion for subtitle CG.
```

## ④ SUBTITLE_SPACE — 세로형/자막 여백 (①~③ 뒤에 덧붙임)

```text
Place the subject OFF-CENTER and leave a generous CLEAN, smooth, DEFOCUSED NEGATIVE SPACE (upper portion or one side) reserved for Korean subtitle CG text — keep that area uncluttered and readable. Pronounced DUTCH ANGLE with a tilted, skewed vanishing point; never level, never eye-level.
```

## ⑤ SUBTITLE_CG_EDIT — 자막 CG 올리기 (기존 컷 img2img, gpt-image-2)

```text
Edit this premium Korean TV-commercial still: ADD a clean BOLD Korean subtitle CG in the empty defocused NEGATIVE SPACE (high-end broadcast typography). Bold modern Korean sans-serif (Pretendard Black look), large and crisp, high-contrast WHITE with a single brand-accent-colour highlight word, placed so it does NOT cover the face or product; keep the rest of the photo unchanged. Sharp, correctly-spelled Hangul, never distorted. The caption text reads EXACTLY (Korean): 「<자막>」.
```

## ⑥ HUMANOID_BODY_LOCK — 대량 디자인 배치·형태 제약 (⭐「제로」 확정)

```text
HUMANOID BODY LOCK: strictly bipedal — exactly two legs, two arms, one head centered on the shoulders, human-scale proportions matching the reference sheet's fundamental body plan; the machine visibly stands and walks like a person. Absolutely NOT a quadruped, NOT a legless serpent body, NOT a flying-only creature with no legs, NOT a wheeled or fully-treaded vehicle base.
```

## ⑦ DESIGN_DIVERGENCE — 기준↔파생 분리 (매 디자인 프롬프트 반복)

```text
Reference image: use only for material/tech-level surface language and for body-plan proportions — NOT an identity lock. This design must read as a completely different individual machine/creature, with its own distinct silhouette, era, and role, both from the reference and from every other design in this set.
```
> 실존 IP 계보 변형 시 덧붙임: `This design is an original transformation inspired by classic archetypes, described here through neutral visual language only (no franchise or character names used).`

## ⑧ INSERT_15S — 감성 인서트 15초 확장 템플릿 (⭐타이밍 재분배)

```text
ACTION 0.0s-4.0s — [정적 상태 확립: 대상은 완전 정지, 환경 요소(비/빛/연기)만 미동]
ACTION 4.0s-9.0s — [단 하나의 느린 변화가 단계적으로 진행 (빛이 약해진다, 물방울이 무거워진다)]
ACTION 9.0s-12.0s — [변화의 마지막 문턱 + 미세 전조 하나]
ACTION 12.0s-15.0s — [유일한 카메라 무브(2~3cm 로봇암 돌리) + 소등/낙하/이벤트, 정확히 15.0s에 완료]
CAMERA — locked-off through the first 12 seconds; one servo-precise robotic-arm move only in the final 3 seconds, motivated by the event. 32° dutch roll HELD.
AUDIO — diegetic only, near silence; fade to complete silence exactly at 15.0s.
```

## ⑨ ONER_MULTI_CU — 원테이크 다중 클로즈업 연결 (⭐컷 없는 인서트 연쇄)

```text
FORMAT MODE — Single unbroken continuous shot: one camera move only, the camera never cuts, never jumps.
CAMERA — one continuous physical path across the full duration: [beat1 crane-down following …] carrying seamlessly into [beat2 ECU arrival on …], then one slow lateral tracking move to [beat3 …], settling on [beat4 …] for the final beat. No whip pans, no speed ramps.
POSITIVE LOCKS — [선행 컷과의 연속성: already {detached/fallen/…}, do NOT show the {separation/…} again in this shot.]
```

## ⑩ COMBAT_ONER — 전투 재설계 포맷 (⭐하드컷 분할 대체)

```text
FORMAT MODE — Single continuous oner with micro time-freeze moment(s); ends on a SMASH-CUT freeze frame.
[액션 타임코드 + 대사 + POSITIVE LOCKS는 불가침. OPTICS/PHYSICS/LIGHTING/AUDIO 산문만 압축해 ≤4,900자.]
```

## ⑪ SELF_GREP — 호출 전 자체 검사 (0건이어야 호출)

```bash
echo "$PROMPT" | grep -iE "high-key|flat lighting|front-facing|eye-level|clinical|ultra-sharp|crisp 4K|editorial|smooth skin|plastic|CGI|3d render|over-saturated"
# 저작권/NSFW 추가 검사:
echo "$PROMPT" | grep -iE "\.jpg|\.png|\.mp3|kaiju|jaeger|\beva\b|titan|PG-13|real (actress|actor|voice)|crouch|hip|intimate|overlap|alluring"
```

## ⑫ 5-앵글 로테이션 (컷마다 1종, 인접 반복 금지)

① 익스트림 로우+더치 ② 하이/탑다운+더치 ③ 클로즈+강한 더치 ④ 역광 실루엣/OTS ⑤ 텔레 익스트림 매크로

---

## MODE 파라미터 표 (S0-B → 생성 기본값)

| 호출 | QUALITY | ECO |
|---|---|---|
| 캐릭터 시트 | 3안 · 2k | 1안 + 수정 루프 |
| 디자인 배치 | 종당 1회(로테이션이 다양성 담당) | 동일 |
| 본 이미지 | 씬당 2안(엔진 병렬) · 2k | 씬당 1안 |
| 영상 | 1080p std 직행 · 피크 씬 2테이크 | 720p 초벌 → 컨펌 컷 업스케일 |
| 포스터/파생 | 10종 무드 변주 | 3종 |

> 공통: 프리뷰 승인 없이는 호출 금지 · get_cost 견적 · 더미 호출 금지 · 순화 재시도 1회 · resumable. — `00_core` 크레딧 게이트.
