# 1화 대사 컷 — Seedance(영상+소리 한 번에) 프롬프트 v2 · 「막차」 성공 형식 (초안, 2026-12-03, 클로드2 작성)

**초안이다.** v1(`1화_Seedance대사컷_v1_초안.md`, 한국어)을 `00_지침/더빙_작업법_1997.md` **4-1절** 영어 형식으로 고쳐 썼다. 서브 클로드가 그대로 복사해 쓴다. 이미지·영상·음성은 만들지 않았다(크레딧 0). 대사는 `01_기획/대본/1화_대사_최종표.md` 그대로(1번은 12/03 변경으로 **담임(화면 밖)**, 대사 `십 분 더 공부하면, 마누라 얼굴이 바뀐다!`). 프롬프트 안 숫자는 읽는 대로 "십 분"이고 자막 글자는 "10분"이다.

공통 설정: **9:16 · 720p · 오디오 ON** (`generate_audio: true`). 목소리 샘플은 승인된 **44.1kHz 스테레오 WAV 그대로**(가공 안 함). 소리는 영상에서 나온 것을 그대로 쓰고 늘리지 않는다(자르기만, 컷 사이 주변음 0.15초 크로스페이드).

규칙 요약(지킨 것): 프롬프트는 영어, 대사만 한국어 / 줄마다 초 구간과 `@Audio N` / 한 컷 말하는 사람 1명(시험 B만 3줄) / 나이·성별 묘사 대신 이름+@Image / 실제 학교·연예인 이름 없음 / 웃음은 행동(`giggles`) / **시선 방향이 핵심인 컷은 컷을 나눔**(세라 12, 유진 16) / 아이레벨 금지(`slightly low angle` / `slightly high angle`) / 사고 방지 3줄은 모든 컷에 그대로.

## 0. 사고 방지 줄 (모든 프롬프트 끝에 그대로 — 아래 블록에 이미 넣었다)
```
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
```

## 1. 시험용 2개 (서브가 이 둘부터)

### 시험 A — 세라 12 "…발 치워." (시선 지시가 핵심이라 **2컷으로 나눔**)
참조: `@Image 1`=세라 얼굴(`Sera_disguise`, 안경·높은 번·남색 블레이저), `@Audio 1`=`04_생성기록/목소리원본/세라.wav`. 

**A-1 (3초, 대사 없음 — 밟힌 손수건을 내려다보는 응시)**
```
photorealistic Korean 1997 high school drama, a quiet Seoul street lined with ginkgo trees beside a grey school wall, late October late afternoon, warm low backlight with a golden rim light on her hair.
@Image 1 is Sera. Keep faces, hair, outfits exactly.
0-1.5s: Sera lowers her eyes toward the ground, her eyelids narrowing slightly, lips closed.
1.5-3s: she closes her eyes for a beat and lets out one long slow breath through her nose, her jaw tightening once, then her spine straightens.
Nobody speaks in this shot.
nobody looks at the camera, no music, no captions.
Camera: medium close-up, three-quarter view, slightly low angle, locked off.
```
**A-2 (5초, 대사 — 똑바로 보며 낮은 경고)**
```
photorealistic Korean 1997 high school drama, a quiet Seoul street lined with ginkgo trees beside a grey school wall, late October late afternoon, warm low backlight with a golden rim light on her hair.
@Image 1 is Sera. Keep faces, hair, outfits exactly.
0-2s: Sera opens her eyes and stares straight ahead without blinking, her chin level, one hand open and still at her side.
2-3.5s: she says low and flat with restrained anger, slow pace, never raising her voice, EXACT Korean: "…발 치워." Her voice identity comes from @Audio 1.
3.5-5s: she lets out one short breath through her nose, lips closed.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: close-up, three-quarter view, slightly low angle, locked off.
```
- 편집에서 A-1 끝 → A-2 앞 0.3초를 이어 붙인다(v7 컷 20 G8 v3와 같은 자리).
- 참고: 한 컷 원샷(내려다봄 → 응시 → 대사)도 비교용으로 한 번 뽑아 시선 지시가 따라지는지 본다(상한 20 안에서, 서브 판단).

### 시험 B — 유진 무리 6~8 (3줄 1컷, 9초)
참조: `@Image 1`=유진, `@Image 2`=패 A, `@Image 3`=패 B / `@Audio 1`=`유진.wav`, `@Audio 2`=`패A.wav`, `@Audio 3`=`패B.wav`. 얼굴 3명이라 체크리스트(얼굴 2명까지)와 부딪친다. 목소리가 섞이면 4절 분할안.
```
photorealistic Korean 1997 high school drama, a Seoul street lined with ginkgo trees beside a grey school wall, late October late afternoon, warm low backlight with golden rim lights on their hair.
@Image 1 is Yujin on the left, @Image 2 is friend A in the middle, @Image 3 is friend B on the right. Keep faces, hair, outfits exactly. The three stand side by side, framed above the chest, and speak one at a time; only the speaker's lips move.
0-3s: Yujin lifts her chin, squints one eye and pouts, says in a prim, mocking voice, EXACT Korean: "저 빵떡 뭐야? 격 떨어지게." Her voice identity comes from @Audio 1.
3.4-5.6s: friend A tilts her head toward Yujin and says lightly and casually, EXACT Korean: "전학 왔다던데." Her voice identity comes from @Audio 2.
6-9s: friend B folds her arms and says with a scoffing breath, EXACT Korean: "어디서 저런 호박이 굴러왔냐." Her voice identity comes from @Audio 3. Then she gives one short snort.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: medium close-up three-shot, slightly low angle, locked off.
```

## 2. 컷별 @Image·@Audio 배정과 길이
`v9b 시각`은 코덱스 답(`rough/코덱스_답_1화편집본v9b.md`, 이 저장소에 없음)의 말끝 표로 서브가 채운다. 필요 길이 = 음절 ÷ 5.5 + 1초. 전부 9:16 · 720p · 오디오 ON.

| 컷 | 최종표 # | v6d 시각 | v9b 시각 | 말하는 사람 | @Image | @Audio | 필요 → 생성(초) |
|---|---|---|---|---|---|---|---|
| 담임 1 (편집표 3, 급훈 액자) | 1 | 00:04–05 | (서브) | 담임(화면 밖) | 없음(빈 액자 장면) | 1=`담임.wav` | 3.9 → 5 |
| 학생 2 (편집표 4) | 2 | 00:07–08 | (서브) | 남1 | 없음(군중, 얼굴 요소 없음) | 1=`남1.wav` | 3.2 → 5 |
| 유진 6 (편집표 11) | 6 | 00:22–23 | (서브) | 유진 | 1=유진 | 1=`유진.wav` | 2.8 → 5 |
| 패 A 7 (편집표 12) | 7 | 00:24–25 | (서브) | 패 A | 1=패 A, 2=패 B | 1=`패A.wav` | 2.1 → 5 |
| 패 B 8 (편집표 13) | 8 | 00:26–28 | (서브) | 패 B | (시험 B 전용 / 4절 분할안) | `패B.wav` | 3.2 → 5 |
| 패 A 9 (편집표 14) | 9 | 00:28–30 | (서브) | 패 A | 1=패 A, 2=패 B | 1=`패A.wav` | 2.6 → 5 |
| 유진 10 (편집표 16) | 10 | 00:35–36 | (서브) | 유진 | 1=유진 | 1=`유진.wav` | 2.3 → 5 |
| 세라 12 A-1/A-2 (편집표 20) | 12 | 00:46 | (서브) | 세라 | 1=세라 | 1=`세라.wav` (A-2만) | 1.5 → 3 + 5 |
| 유진 13 (편집표 21) | 13 | 00:47 | (서브) | 유진 | 1=유진 | 1=`유진.wav` | 1.2 → 4 |
| 유진 16a/16b (편집표 24) | 16 | 00:53–54 | (서브) | 유진 | 1=유진 | 1=`유진.wav` (16b만) | 1.7 → 3 + 4 |

**다시 안 만듦(대사 없는 컷):** 걷기·손·풍경·점수판·부츠 인서트·가방 쏟기 등 대사 없는 컷 전부.
**다시 안 만듦(화면 밖·군중 대사):** 최종표 3·4·5(남학생들·남2 밖/군중 야유), 8(패 B 밖), 11(유진, 손 인서트 위), 14(도현 멀리), 15(남학생들 수군거림), 17(세라 화면 밖 속마음). 입이 안 보이는 컷이라 이 방식으로 새로 만들 수 없다. 11·17은 "물어볼 것"에 제안.

## 3. 컷별 프롬프트

### 담임 1 — 급훈 액자 위 "십 분 더 공부하면, 마누라 얼굴이 바뀐다!" (5초, 화면 밖 목소리)
참조: `@Audio 1`=`담임.wav`(이미지 없음). 종소리는 생성하지 않는다(끝 음절 뒤 0.2초에 편집에서 얹음).
```
photorealistic Korean 1997 boys' high school drama, an empty classroom, late afternoon, warm amber sun through tall windows with chalk dust floating in the light.
No person is visible: a plain wooden picture frame hangs above a green chalkboard holding a blank cream-colored paper board, completely empty. The teacher is off-screen; his voice identity comes from @Audio 1.
0-0.4s: quiet room tone.
0.4-3.6s: off-screen male teacher voice, deep, low and stern, lecturing slowly and clearly like reading a school motto, EXACT Korean: "십 분 더 공부하면, 마누라 얼굴이 바뀐다!" His voice identity comes from @Audio 1.
3.6-5s: the room falls quiet again; no bell.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: close-up of the frame, slightly low angle, locked off.
```
- 변형(총괄 지시서 `1화_1번대사_담임목소리`의 "앞 문장 붙였다 자르기"): `0.4-1.6s: …EXACT Korean: "자, 다들 들어."` 줄을 앞에 더하고 편집에서 잘라 낸다. 이 줄은 최종표에 없는 말이라 **쓰지 않는 쪽이 기본**, 말투가 안 살 때만.

### 학생 2 — 담장 "웃기네! 내 마누란 내가 찾는다!" (5초)
참조: 얼굴 요소 없음(군중), `@Audio 1`=`남1.wav`.
```
photorealistic Korean 1997 high school drama, a grey school wall beside a ginkgo-lined street, late October late afternoon, warm low sun behind the students.
No image reference: a group of tall, broad-shouldered students in plain dark navy school uniforms with no badges and no lettering lean over a chest-high concrete wall, faces unremarkable; only the front student speaks, and his voice identity comes from @Audio 1.
0-2.5s: the front student leans over the wall, his eyebrows jumping up, and shouts with a cocky grin, loud and playful, EXACT Korean: "웃기네! 내 마누란 내가 찾는다!" His voice identity comes from @Audio 1.
2.5-5s: he raises one fist and grins; the students behind him shove each other's shoulders and laugh without words at different moments.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: medium shot from low behind the wall looking up, slightly low angle, locked off.
```

### 유진 6 — "저 빵떡 뭐야? 격 떨어지게." (5초)
참조: `@Image 1`=유진, `@Audio 1`=`유진.wav`.
```
photorealistic Korean 1997 high school drama, a Seoul street lined with ginkgo trees beside a grey school wall, late October late afternoon, warm low backlight with a golden rim light on her hair.
@Image 1 is Yujin. Two blurred friends stand behind her and stay silent. Keep faces, hair, outfits exactly. Framed above the chest.
0-3s: Yujin lifts her chin, looks someone up and down, squints one eye and pouts, says in a prim, mocking voice, EXACT Korean: "저 빵떡 뭐야? 격 떨어지게." Her voice identity comes from @Audio 1.
3-5s: only the right corner of her mouth lifts; her eyes stay cold.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: close-up, three-quarter view, slightly low angle, locked off.
```

### 패 A 7 — "전학 왔다던데." (5초)
참조: `@Image 1`=패 A, `@Image 2`=패 B, `@Audio 1`=`패A.wav`(패 B는 말하지 않음).
```
photorealistic Korean 1997 high school drama, a Seoul street lined with ginkgo trees beside a grey school wall, late October late afternoon, warm low backlight with golden rim lights on their hair.
@Image 1 is friend A on the left, @Image 2 is friend B on the right. Keep faces, hair, outfits exactly. Framed above the waist. Only friend A speaks.
0-2.5s: friend A lifts her chin slightly and says lightly and casually, EXACT Korean: "전학 왔다던데." Her voice identity comes from @Audio 1.
2.5-5s: friend B gives a short scoffing breath through her nose and folds her arms, saying nothing.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: medium two-shot, slightly low angle, locked off.
```

### 패 A 9 — "도로 돌려보내 줘야지." (5초)
참조: 7과 같음.
```
photorealistic Korean 1997 high school drama, a Seoul street lined with ginkgo trees beside a grey school wall, late October late afternoon, warm low backlight with golden rim lights on their hair.
@Image 1 is friend A on the left, @Image 2 is friend B on the right. Keep faces, hair, outfits exactly. Framed above the waist. Only friend A speaks.
0-3s: friend A tilts her head toward friend B, narrows her eyes and says in a teasing, lowered voice, EXACT Korean: "도로 돌려보내 줘야지." Her voice identity comes from @Audio 1.
3-5s: friend A giggles with one shoulder shrug; friend B smirks half a beat later, saying nothing.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: medium two-shot, slightly low angle, locked off.
```

### 유진 10 — "야, 빵떡. 이리 와 봐." (5초)
참조: `@Image 1`=유진, `@Audio 1`=`유진.wav`.
```
photorealistic Korean 1997 high school drama, a Seoul street lined with ginkgo trees, late October late afternoon, warm low backlight with a golden rim light on her hair.
@Image 1 is Yujin. Keep faces, hair, outfits exactly. Framed above the chest.
0-3s: Yujin lifts her chin and looks down her nose, flicks two fingertips, says slowly in a contemptuous voice, EXACT Korean: "야, 빵떡. 이리 와 봐." with a half-second pause after "빵떡." Her voice identity comes from @Audio 1.
3-5s: only the right corner of her mouth lifts.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: close-up, three-quarter view, slightly low angle (she looks down on someone), locked off.
```

### 유진 13 — "뭐?" (4초)
참조: `@Image 1`=유진, `@Audio 1`=`유진.wav`.
```
photorealistic Korean 1997 high school drama, a Seoul street lined with ginkgo trees, late October late afternoon, warm low backlight with a golden rim light on her hair.
@Image 1 is Yujin. Keep faces, hair, outfits exactly. Framed above the chest.
0-1.5s: Yujin's sneer stays on her mouth while the skin around her eyes stiffens and she stops blinking; she says in a low, short, startled voice, EXACT Korean: "뭐?" Her voice identity comes from @Audio 1.
1.5-4s: her mouth stays half-closed and frozen; her breath catches once.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: close-up, three-quarter view, slightly high angle (now she is the one pressed down), locked off.
```

### 유진 16 — "…태오 오빠?" (시선 지시가 핵심이라 **2컷으로 나눔**)
참조: `@Image 1`=유진, `@Audio 1`=`유진.wav`(16b만).

**16a (3초, 대사 없음 — 화면 밖의 누군가를 보고 굳음)**
```
photorealistic Korean 1997 high school drama, a Seoul street lined with ginkgo trees at sunset, warm low backlight with a golden rim light on her hair.
@Image 1 is Yujin. Keep faces, hair, outfits exactly. Framed above the chest.
0-3s: Yujin's cold sneer drops, her eyes widen and fix on something far down the street to the left, her lips part slightly; she stays completely still.
Nobody speaks in this shot.
nobody looks at the camera, no music, no captions.
Camera: close-up, three-quarter view, slightly high angle, locked off.
```
**16b (4초, 대사)**
```
photorealistic Korean 1997 high school drama, a Seoul street lined with ginkgo trees at sunset, warm low backlight with a golden rim light on her hair.
@Image 1 is Yujin. Keep faces, hair, outfits exactly. Framed above the chest.
0-2s: Yujin, dazed, her lips parted, says in a small breathy voice, EXACT Korean: "…태오 오빠?" Her voice identity comes from @Audio 1.
2-4s: she smooths her bangs quickly with two fingertips, then holds still with a small hopeful look.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: close-up, three-quarter view, slightly high angle, locked off.
```

## 4. B 분할안 (시험 B에서 목소리가 섞일 때)
유진 6 · 패 A 7을 위 3절 그대로 쓰고, 패 B 8은 1화에서 화면 밖이라 v9b 더빙을 유지한다. 패 B 목소리가 꼭 필요하면 아래 한 컷(5초). 참조: `@Image 1`=패 B, `@Audio 1`=`패B.wav`.
```
photorealistic Korean 1997 high school drama, a Seoul street lined with ginkgo trees beside a grey school wall, late October late afternoon, warm low backlight with a golden rim light on her hair.
@Image 1 is friend B. Keep faces, hair, outfits exactly. Framed above the waist.
0-3s: friend B folds her arms and says with a scoffing breath, EXACT Korean: "어디서 저런 호박이 굴러왔냐." Her voice identity comes from @Audio 1.
3-5s: she gives one short snort and tilts her head.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: medium shot, slightly low angle, locked off.
```

## 5. 제안 컷 (picture가 바뀌므로 총괄 결정 후)
**P-17 세라 엔딩 혼잣말 (입을 거의 안 여는 컷, 5초)** — 최종표 17은 화면 밖(입 닫은 얼굴 위)이라 이 방식으로 못 만든다. 카드(입 닫음)와 달라진다. 참조: `@Image 1`=세라, `@Audio 1`=`세라.wav`.
```
photorealistic Korean 1997 high school drama, a Seoul street lined with ginkgo trees at sunset, warm low backlight with a golden rim light on her hair.
@Image 1 is Sera. Keep faces, hair, outfits exactly.
0-1s: Sera lets out a long exasperated sigh through her nose, her shoulders sinking.
1-4s: she mutters under her breath with her lips barely parting, flat and weary, EXACT Korean: "아… 진짜 시끄럽다. …하. 쟤보다 더 귀찮아." Her voice identity comes from @Audio 1.
4-5s: she pushes her glasses up with one finger and holds still, lips closed in a small sulky pout.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: close-up, front-facing three-quarter view, slightly low angle, locked off.
```

## 6. 판정 때 볼 것 (제미나이용 메모)
- 받아쓰기(faster-whisper)로 최종표 글자와 비교, 끝 음절이 안 잘렸는지(말 끝 0.3~0.5초 여유), **참조 음성 속 말이 섞이지 않았는지**.
- 입 맞춤, 감정(입이 눈보다 먼저 움직이면 가짜), 발음, 같은 인물 목소리가 컷마다 같은지.
- 시선 지시(세라 12, 유진 16)가 나눠 만든 컷에서 지켜지는지.

## 물어볼 것
1. **v9b 시각**: 말끝 표가 코덱스 답에 있고 이 저장소에 없다. v6d 시각으로 적었고 v9b 칸은 서브가 채운다.
2. **담임 1**: 담임 목소리 샘플(`담임.wav`, 44.1kHz 스테레오)이 있어야 한다. 종소리는 생성하지 않고 편집으로 얹는다고 적었다(지시서: 끝 음절 뒤 0.2초). 총괄 지시서의 "자, 다들 들어." 앞 문장은 최종표에 없는 말이라 변형으로만 적었다.
3. **시험 A를 둘로 나눔**: 총괄 예시(교실 책상)와 달리 12번은 하굣길 길목 장면이라 길목 문구로 썼다. 원샷 비교용 한 컷을 서브가 뽑을지 판단.
4. **화면 밖 감정 줄 11·17**은 못 만든다. 17 제안 컷(5절)은 카드와 달라지니 총괄 결정이 필요하다. 11(유진, 손 인서트 위)은 유진 얼굴 컷으로 바꿀지 결정.
5. **유진 16이 입으로 말함**: 신규컷 카드 3("입으로 말하지 않고 J컷")과 다르다.
6. **시험 B 얼굴 3명**: 체크리스트(2명까지)와 충돌, 섞이면 4절.
7. **패 A·B 요소**: `YujinGangA/B`가 아직 없으면 N2 v1 프레임을 @Image로 쓴다(얼굴이 작다).
8. **남1·담임**: 이미지 참조 없이 목소리만 쓴다(담임은 화면 밖, 남1은 군중). 남1 얼굴이 컷마다 달라도 되는지.
9. **720p 크레딧**: 4-1절 기준이 720p라 이전 480p 시안보다 비싸다. 서브가 견적(컷 수 × 크레딧)을 `## 답`에 적는다.
