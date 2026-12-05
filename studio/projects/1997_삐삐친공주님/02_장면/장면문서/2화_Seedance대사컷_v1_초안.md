# 2화 대사 컷 — Seedance(영상+소리 한 번에) 프롬프트 v1 · 4-1 영어 형식 (초안, 2026-12-05, 클로드2 작성)

**초안이다.** `02_장면/장면문서/2화_오빠들_v8_초안.md`(26컷 68.0초)와 `01_기획/대본/2화_대사_최종표_v8_초안.md`를 `00_지침/더빙_작업법_1997.md` 4-1절 영어 형식으로 옮겼다. 서브 클로드가 그대로 복사해 쓴다. 이미지·영상·음성은 만들지 않았다(크레딧 0). 카메라는 총괄 추천표 `02_장면/장면문서/2화_카메라_추천_v1.md`를 `00_지침/카메라_도구상자.md`에 비추어 컷마다 반영했고, **맞지 않는 것은 아래 표에 이유를 적어 되돌렸다.** 컷 길이는 v8 그대로다(합계 68.0초 불변).

공통: **9:16 · 480p · 오디오 ON**. 목소리 샘플은 승인된 44.1kHz 스테레오 WAV 그대로(`04_생성기록/목소리원본/{태오,도현,진우,유진,세라}.wav`). 한 컷 안에서 말하는 사람은 1명. 화면 밖 목소리(남고생 1, 도현 사진 줄, 내레이션, 유진 속삭임)는 Seedance가 아니라 **별도 오디오**로 얹는다.

## 0. 모든 프롬프트 끝에 그대로 (사고 방지 3줄)
```
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
```
제미나이 보강(12/04) 반영: ① 교복 인물은 매 프롬프트에 `empty chest, no vest, no badge, no name tag` + 쇄골~가슴 위 프레이밍 ② 말이 끝난 뒤 0.5초 정지(손동작 금지, 단 2-05 팔꿈치·2-18 시선은 장면의 핵심 동작이라 예외로 두고 표에 적음) ③ 화면 안 말하는 사람은 1명.

## 1. 카메라 반영 표 (총괄 추천 → 클로드2 판정)

| 컷 | 총괄 추천 | 판정 | 프롬프트에 쓴 무브 / 되돌린 이유 |
|---|---|---|---|
| 2-02 태오 | 로우 아크(오른쪽, 느리게) + 역광 플레어 | **수용** | `slow arc right`. 대사 컷에 아크는 도구상자가 허용(얼굴이 크게 안 변함). 대사 구간(1.1~2.6초)에는 아크를 더 늦춰 입 모양 유지 |
| 2-05 도현 | 천천히 돌리 아웃(투샷 → 담벼락 남학생들 공개) | **수용(조건)** | `very slow dolly out`. 뒤 남학생들은 **얼굴 안 읽히는 흐린 실루엣만**(2-06에서 가슴 아래만 보여야 하므로 얼굴 공개 금지) |
| 2-07 진우 | 유지(느린 푸시인) | **유지** | `slow push-in` |
| 2-09 유진 | 은은한 돌리 줌(버티고) | **수용(대체안 있음)** | `subtle dolly zoom`. 얼굴 크기가 고정이라 대사 컷에 쓸 수 있으나 배경이 일그러지며 얼굴이 흐를 수 있다. 2번 뽑아 흐르면 `slow push-in`으로 되돌림(서브 판단) |
| 2-11 세라 | 핸드헬드(살짝) | **수용** | `slight handheld`. 대사가 짧은 한 줄(2.2~3.2초)이라 위험 낮음. 흔들림이 얼굴을 깨면 `locked-off` |
| 2-13 도현 | 틸트 다운(1997 간판 → 가게 안 도현) | **되돌림** | ① 간판의 "1997" 글자는 생성에서 깨지고(글자 금지 규칙, 지침 2-B) ② 간판(밖) → 안으로 한 테이크에 이어 가면 장소·인물·접시 동작 3개가 한 샷에 섞인다(한 샷 한 무브·한 동작 규칙). → `locked-off` 유지. 장소 기준은 상단 자막 `잠시 후 · 학교 앞 분식집`으로 이미 열림. 간판을 쓰려면 **1초 별도 인서트**가 필요해 본편 길이가 늘어난다(총괄 결정) |
| 2-14 세라 | 고정 + 광각 근접(살짝) | **수용** | `locked-off`, 28mm 근접(볼이 살짝 빵빵하게). 먹기 → 삼킨 뒤 말하기 순서 유지 |
| 2-18 세라 | 유지(고정) | **유지** | `locked-off` |
| 2-23 세라 | 유지(느린 푸시인) | **유지** | `slow push-in`, 단일 테이크 |
| 2-24 유진 | 더치 틸트 + 터지는 순간 크래시 줌 | **일부만 수용** | 더치 틸트(기울어진 프레임, **고정**)는 수용. 크래시 줌은 **되돌림**: 한 샷에 무브 2개이고 대사가 크래시 줌 직후 이어져 입·얼굴이 깨질 위험이 크다. → 편집에서 풍선 터지는 0.8초에 **디지털 펀치인 110%**로 대신(크레딧 0) |

2-01(스피드 램핑), 2-03(크레인 다운), 2-04(랙 포커스), 2-06·2-15~17(휩팬·스냅 줌), 2-08·2-12(매치컷), 2-10(OTS 팬), 2-19~22·2-25·2-26은 **대사 컷이 아니므로 이 문서 범위 밖**이다(장면 문서 v9에서 이어 반영, 아래 "총괄에게" 참고).

## 2. 컷별 @Image·@Audio 배정과 길이

필요 길이 = 음절 ÷ 5.5 + 1초. 컷 길이는 v8 그대로.

| 컷 | 대사(최종표 v8) | 음절 | 필요(초) | 컷(초) | @Image | @Audio |
|---|---|---|---|---|---|---|
| 2-02 | 태오 "…우유는 마시는 거야." | 8 | 2.5 | 3.6 | 1=태오(`Taeo`) | 1=`태오.wav` |
| 2-05 | 도현 "어이구 우리 막내~ 누가 빵떡이래? 내 눈엔 백설기인데!" + "윽." | 22 | 5.0 | 5.8 | 1=도현, 2=세라 | 1=`도현.wav` |
| 2-07 | 진우 "이거, 소중한 거지?" | 7 | 2.3 | 2.5 | 1=진우 | 1=`진우.wav` |
| 2-09 | 유진 "오빠들~ 안녕하세요?" | 8 | 2.5 | 4.2 | 1=유진 | 1=`유진.wav` |
| 2-11 | 세라 "…주웠어." | 3 | 1.5 | 3.8 | 1=세라 | 1=`세라.wav` |
| 2-13 | 도현 "배고프지? 우리 막내 전학 기념, 순대 쏜다!" | 16 | 3.9 | 4.5 | 1=도현, 2=세라, 3=분식집 기준 컷(장소 고정) | 1=`도현.wav` |
| 2-14 | 세라 "와, 이거 진짜 얼마만이야. 그리웠다." | 14 | 3.5 | 4.6 | 1=세라, 2=분식집 기준 컷 | 1=`세라.wav` |
| 2-18 | 세라 "오빠들 왜 자꾸 따라와. 귀찮게." | 12 | 3.2 | 3.2 | 1=세라, 2=분식집 기준 컷 | 1=`세라.wav` |
| 2-23 | 세라 "아줌마, 여기 순대 간 많이요!" | 11 | 3.0 | 4.0 | 1=세라, 2=분식집 기준 컷 | 1=`세라.wav` |
| 2-24 | 유진 "빵떡 주제에… 감히 오빠들을." | 11 | 3.0 | 4.4 | 1=유진 | 1=`유진.wav` |

**Seedance로 안 만드는 대사:** 남고생 1 "저 빵떡이…"(2-08 끝~2-09 앞 J컷), 도현 "야, 이거 아직도 갖고 다니냐?"(2-11 0~2.0초 오버랩), 내레이션(2-12), 유진 속삭임(2-25). 전부 별도 오디오.

**2-18 주의:** 필요 3.2초 = 컷 3.2초라 여유가 0이다. 말 끝이 잘리면 서브가 클립을 4초로 뽑고 편집에서 줄인다(본편 길이는 불변).

## 3. 프롬프트

공통 말머리(모든 컷 앞에 한 줄로 붙인다)는 컷마다 아래 블록에 이미 넣었다.

### 2-02 · 태오 — "…우유는 마시는 거야." (3.6초, 로우 아크)
```
photorealistic Korean 1997 TV drama, a Seoul street beside a grey school wall, warm late-October late afternoon, low amber sun behind him, golden rim light and one soft lens flare.
@Image 1 is Taeo. Keep face, hair, outfit exactly. A tall young man in a black stand-collar jacket over a white T-shirt, a thin wired earphone cord around his neck with small round foam-padded 1990s earphones, no remote, no in-ear buds; empty chest, no badge, no name tag, no lettering. Framed above the chest.
0-0.5s: a hand from the right edge catches the wrist of an arm in a grey hoodie sleeve at the left edge (her face outside the frame) and stops it.
0.5-1.1s: he takes a plain white gable-top paper milk carton into his own hand and drinks one short sip, throat moving once, no blinking, eyes locked on her off-frame left.
1.1-2.6s: he lowers the carton and says flat and low at normal speed, never whispering, EXACT Korean: "…우유는 마시는 거야." His voice identity comes from @Audio 1.
2.6-3.6s: he holds still, carton in hand, no smile, eyes still locked on her.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: low angle at chest height, close-up, 85mm f/1.4, slow arc right around him (very slow during the line), normal speed.
Avoid: punching, smiling, a paper cup, a lid or straw, readable lettering.
```

### 2-05 · 도현 — "어이구 우리 막내~" (5.8초, 느린 돌리 아웃)
```
photorealistic Korean 1997 TV drama, a Seoul street beside a grey school wall, warm late-October late afternoon, low amber sun behind them, golden rim light.
@Image 1 is Dohyun on the left, @Image 2 is Sera on the right. Keep faces, hair, outfits exactly. Dohyun: a tall young man, fitted navy blazer worn open, loosened striped tie, brown wavy middle-parted hair; Sera: oversized navy blazer, thick black glasses, high messy bun. Empty chests, no badge, no name tag, no lettering. He stands a full head taller than her. Only Dohyun speaks.
0-0.6s: Dohyun already has his right arm draped over Sera's shoulders.
0.6-4.4s: he grins off-screen toward a wall of unseen boys, one eyebrow raised, and says teasingly in a cheerful voice, EXACT Korean: "어이구 우리 막내~ 누가 빵떡이래? 내 눈엔 백설기인데!" His voice identity comes from @Audio 1. At 1.2s Sera squints one eye; at 3.0s her cheeks puff slightly; she says nothing.
4.4-5.0s: Sera nudges his side with her left elbow; he gives a short grunt, EXACT Korean: "윽." and bends slightly forward, arm still around her.
5.0-5.8s: one corner of Sera's mouth rises briefly, then drops flat; both hold still.
Far behind them, blurred silhouettes of schoolboys on a chest-high wall, no faces readable.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: low angle at chest height, medium two-shot, 35mm f/2.8, very slow dolly out, normal speed.
Avoid: hugging with both arms, kissing, hard punching, faces swapped, glasses on the boy, readable faces in the background.
```

### 2-07 · 진우 — "이거, 소중한 거지?" (2.5초, 느린 푸시인)
```
photorealistic Korean 1997 TV drama, a Seoul street beside a grey school wall, warm late-October late afternoon, soft golden backlight.
@Image 1 is Jinwoo. Keep face, hair, outfit exactly. A tall slender young man in a beige knit cardigan over a white collared shirt and dark tie, neat black side-parted hair; empty chest, no badge, no pin, no lettering. Framed above the chest.
0-0.5s: he crouches on one knee, looking up softly, eyebrows relaxed.
0.5-1.9s: he says gently and quietly, EXACT Korean: "이거, 소중한 거지?" His voice identity comes from @Audio 1. As he speaks, both hands rise into the lower frame holding a folded white handkerchief with a faint grey smudge out toward her.
1.9-2.5s: lips closed, mouth corners neutral, no broad smile; he holds still.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: low angle at his chest height, medium close-up, 50mm f/2.8, slow push-in, normal speed.
Avoid: wide eyes, a big smile, readable lettering.
```

### 2-09 · 유진 — "오빠들~ 안녕하세요?" (4.2초, 은은한 돌리 줌)
```
photorealistic Korean 1997 TV drama, a Seoul street beside a grey school wall, warm late-October late afternoon, low amber sun behind her, golden rim light.
@Image 1 is Yujin. Keep face, hair, outfit exactly. A white cropped T-shirt with one plain red inverted triangle and no letters, shoulder-length layered dark-brown hair with thin side-swept bangs, glossy strawberry-pink lip gloss. Framed above the chest, no bare midriff in frame. Behind her two girls in grey hoodie and denim jacket, softly blurred, faces not readable, silent.
0-0.9s: she breathes out once through her nose, her jaw easing.
0.9-1.9s: her mouth smiles first while the skin around her eyes does not move, eyelids narrow and cool, no cheek lift, no creases at the eye corners.
1.9-3.4s: she tilts her head slightly, tucks her hair behind one ear, and sings out in a sugary nasal voice, EXACT Korean: "오빠들~ 안녕하세요?" Her voice identity comes from @Audio 1.
3.4-4.2s: the smile stays on her mouth only; she holds still.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: low angle at chest height, close-up, 85mm f/1.8, subtle dolly zoom (background stretching slowly behind her, her face size constant), normal speed.
Avoid: smiling eyes, cheek lift, a genuine warm smile, full straight bangs, readable faces behind her.
```

### 2-11 · 세라 — "…주웠어." (3.8초, 살짝 핸드헬드)
```
photorealistic Korean 1997 TV drama, a Seoul street beside a grey school wall, warm late-October late afternoon, soft golden backlight.
@Image 1 is Sera. Keep face, hair, outfit exactly. Oversized navy blazer, thick black glasses, high messy bun with a pink bunny-bead hair tie; empty chest, no badge, no name tag, no lettering. Framed above the chest. Only Sera speaks; the boy at the lower right is only an arm and a shoulder with a worn navy backpack, off-frame otherwise.
0-0.6s: from the lower right a hand in a navy blazer sleeve holds out a small faded instant photo teasingly; her eyes follow it without widening.
0.6-1.6s: her right hand snaps forward first and snatches the photo, then she stuffs it into the open backpack on the boy's shoulder.
1.6-2.2s: only the tips of her ears redden slightly; cheeks and lenses stay a normal color.
2.2-3.2s: she looks away to the left, lower lip pushed out slightly, and mutters quietly, EXACT Korean: "…주웠어." Her voice identity comes from @Audio 1.
3.2-3.8s: she holds the look, lips closed.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: high angle looking down, medium close-up, 50mm f/2.8, slight handheld sway (small, steady, not shaky), normal speed.
Avoid: red cheeks, pink blush, tinted lenses, a black backpack, a second hair tie, wide eyes, crying, readable faces on the photo.
```

### 2-13 · 도현 — "배고프지? 우리 막내 전학 기념, 순대 쏜다!" (4.5초, 고정)
```
photorealistic Korean 1997 TV drama, a small snack bar in the late afternoon, warm tungsten bulb above the tables, low amber light through a steamed-up window, a bubbling instant-tteokbokki pan on a green formica table, green melamine plates, an old cassette radio on a shelf, hand-written paper menus with no readable lettering. @Image 3 fixes this room.
@Image 1 is Dohyun, @Image 2 is Sera. Keep faces, hair, outfits exactly. Dohyun: navy blazer open, loosened striped tie, brown wavy middle-parted hair; Sera: oversized navy blazer, thick black glasses, high bun, her worn navy backpack already hanging on the back of her chair at the right foreground. Empty chests, no badge, no name tag, no lettering. The other two boys appear only from the chest down at the frame edge, no faces. Only Dohyun speaks.
0-1.4s: Dohyun walks to the kitchen doorway at the left, where a woman's hands in a flour-dusted apron sleeve pass out a green plate holding only cooked dark-brown sundae liver; he takes it, and begins to speak at 1.0s.
1.4-3.9s: he turns back and sets the plate in front of Sera, saying cheerfully and warmly, EXACT Korean: "배고프지? 우리 막내 전학 기념, 순대 쏜다!" His voice identity comes from @Audio 1. His eyes flick up once to the radio as its volume swells; no hand touches it.
3.9-4.5s: he holds still, grinning.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: low angle at table height, medium shot, 35mm f/2.8, locked-off, normal speed.
Avoid: the woman's face, four faces visible, raw meat, faces swapped, readable lettering.
```

### 2-14 · 세라 — "와, 이거 진짜 얼마만이야. 그리웠다." (4.6초, 고정 + 광각 근접)
```
photorealistic Korean 1997 TV drama, a small snack bar in the late afternoon, warm tungsten bulb above, low amber window light, steam rising from a pan on a green formica table. @Image 2 fixes this room.
@Image 1 is Sera. Keep face, hair, outfit exactly. Oversized navy blazer, thick black glasses, high messy bun; empty chest, no badge, no name tag, no lettering. Framed above the chest.
0-1.7s: she pinches one piece of cooked dark-brown sundae liver between two fingers, lifts it high, tips her head back, drops it into her mouth, then chews with her eyes closing and cheeks full, a little greedy but not a cartoon.
1.7-4.2s: after swallowing, her eyes open wide and bright and she says with plain, unguarded joy, EXACT Korean: "와, 이거 진짜 얼마만이야. 그리웠다." Her voice identity comes from @Audio 1.
4.2-4.6s: she holds still with a small happy look, eyes shining but dry.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: high angle looking down through rising steam, close wide-angle 28mm f/2.8 (cheeks slightly rounded), locked-off, normal speed.
Avoid: tears, wet eyes, exaggerated cartoon eating faces, raw meat, readable lettering.
```

### 2-18 · 세라 — "오빠들 왜 자꾸 따라와. 귀찮게." (3.2초, 고정)
```
photorealistic Korean 1997 TV drama, a small snack bar in the late afternoon, warm tungsten bulb above, low amber window light, steam from a pan on a green formica table. @Image 2 fixes this room.
@Image 1 is Sera. Keep face, hair, outfit exactly. Oversized navy blazer, thick black glasses, high messy bun; empty chest, no badge, no name tag, no lettering. Framed above the chest.
0-0.4s: she freezes as if caught eating.
0.4-0.9s: she pulls the green plate toward herself with both hands.
0.9-3.0s: she grumbles short and flat, EXACT Korean: "오빠들 왜 자꾸 따라와. 귀찮게." Her voice identity comes from @Audio 1. Her words are annoyed while her hands keep the plate close.
3.0-3.2s: chopsticks in hand, she glances up to the upper left.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: high angle looking down through steam, medium close-up, 50mm f/2.8, locked-off, normal speed.
Avoid: a smile, tears, shouting, readable lettering.
```

### 2-23 · 세라 — "아줌마, 여기 순대 간 많이요!" (4초, 느린 푸시인, 단일 테이크)
```
photorealistic Korean 1997 TV drama, a small snack bar in the late afternoon, warm tungsten bulb key, low amber window light, a green melamine plate on a green formica table. @Image 2 fixes this room.
@Image 1 is Sera. Keep face, hair, outfit exactly. Oversized navy blazer, thick black glasses, high messy bun; empty chest, no badge, no name tag, no lettering. Framed above the chest. One continuous take, no cut.
0-0.9s: she keeps chewing slowly without looking at the next table, eyes half-lowered, mouth corners flat.
0.9-1.3s: she swallows and her eyes brighten first with small creases at the corners, her cheeks lifting into a cheerful smile.
1.3-1.7s: she turns her head right toward the counter and raises one hand high.
1.7-3.5s: she calls out brightly, EXACT Korean: "아줌마, 여기 순대 간 많이요!" Her voice identity comes from @Audio 1.
3.5-4.0s: she holds the bright expression.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: low angle at chest height, close-up three-quarter, 85mm f/1.8, slow push-in that does not follow her head turn, single take, normal speed.
Avoid: sneering, an exaggerated cartoon grin, a cut inside the shot, a white bowl instead of the green plate, readable lettering.
```

### 2-24 · 유진 — "빵떡 주제에… 감히 오빠들을." (4.4초, 더치 틸트 고정)
```
photorealistic Korean 1997 TV drama, a narrow Seoul alley in the early evening, an orange sodium streetlamp from above, cool blue shadows, a steamed-up snack-bar window behind her glowing warm with only blurred teenage silhouettes behind the glass, no faces.
@Image 1 is Yujin. Keep face, hair, outfit exactly. A white cropped T-shirt with one plain red inverted triangle, shoulder-length layered dark-brown hair with side-swept bangs, glossy pink lip gloss. Framed above the chest, no bare midriff. Behind her a softly blurred girl in a denim jacket. A plain white balloon string is wound around her right index finger; her left hand hangs low below the frame holding a silver cassette Walkman with no logo.
0-0.8s: she stops blinking and inhales slowly through her nose.
0.8-1.3s: her right thumbnail with glossy pink polish presses the balloon and it pops; she does not blink. The girl behind her flinches.
1.3-3.3s: her jaw tight, she says low and slow, with a half-second pause after "…", never raising her voice, EXACT Korean: "빵떡 주제에… 감히 오빠들을." Her voice identity comes from @Audio 1.
3.3-4.0s: she raises the Walkman from below into the lower frame and looks down at it; the streetlamp glints once across the metal.
4.0-4.4s: only the right corner of her mouth lifts, the left side flat, no teeth, eyes unsmiling.
Use the reference audio only for voice timbre; never speak the words in the reference audio.
Only these Korean lines are spoken, no other words.
nobody looks at the camera, no music, no captions.
Camera: low angle at chest height, medium close-up, 50mm f/2.8, dutch tilt (frame tilted about 12 degrees, held fixed), locked-off, normal speed.
Avoid: shouting, an evil laugh, a warm smile, balloon shards on her face, children's faces behind the glass, a crash zoom.
```
- 편집에서 풍선 터지는 0.8초에 디지털 펀치인 110%(크레딧 0).

## 4. 판정 때 볼 것 (제미나이용 메모)
- 받아쓰기로 최종표 글자와 비교, 끝 음절이 안 잘렸는지, **참조 음성 속 말이 섞이지 않았는지**.
- 입 맞춤, 감정(입이 눈보다 먼저 움직이면 가짜는 2-09만 의도), 같은 인물 목소리가 컷마다 같은지.
- 카메라: 2-02 아크가 입 모양을 깨지 않는지 / 2-09 돌리 줌에서 얼굴이 안 흐르는지 / 2-05 돌리 아웃에서 뒤 남학생 얼굴이 안 보이는지 / 2-11 핸드헬드가 얼굴을 깨지 않는지.
- 2-18 말 끝이 3.2초 안에 안 잘렸는지.

## 총괄에게
1. **카메라 되돌린 2건:** 2-13 틸트 다운(간판 글자 깨짐 + 한 샷에 장소·인물·동작이 섞임), 2-24 크래시 줌(대사 직전 무브 2개). 2-24는 편집 펀치인으로 대신. 2-13은 간판 1초 인서트를 따로 넣을지 총괄·사장님 결정.
2. **대사 없는 컷의 카메라 추천**(2-01 램핑 … 2-26 드론·프리즈)은 이 문서 범위 밖이다. 장면 문서에서 컷표 `움직임` 칸에 반영해야 한다. 지금 v8 컷표는 대부분 "고정"이라 도구상자 규칙 2(고정이 절반 초과 금지)에 걸린다. **장면 문서 v9를 따로 쓸지** 알려 주면 총괄 추천표 그대로 옮긴다.
3. **앞으로의 규칙**(사장님 12/05): 장면 문서는 컷마다 `카메라_도구상자.md`에서 **먼저 고르고** `움직임`·`구도`·`전환`과 "왜"를 적는다. 맞지 않는 건 이유와 함께 되돌린다. 3화부터 이렇게 쓴다.
4. 2-18은 길이 여유가 0이다(위 2절).
5. 분식집 기준 컷(`@Image 3`/`2`)은 2-13을 먼저 뽑아 그 프레임을 쓴다(생성 체크리스트 "같은 장소는 기준 컷 하나 고정").
6. 꼬리 오토바이·배달 소리(현황판 확정)는 소리만이라 이 문서에 넣지 않았다.

## 총괄 답 (2026-12-05)
1. **되돌림 2건 수용.** 2-13 간판 인서트는 넣지 않는다(길이 그대로). 2-24는 편집 펀치인 110%로.
2. **장면 문서 v9를 쓴다.** 대사 없는 컷의 카메라(2-01 램핑, 2-03 크레인 다운, 2-04 랙 포커스, 2-06·2-15~17 휩팬·스냅 줌, 2-08·2-12 매치컷, 2-10 OTS 팬, 2-19 유리 반사, 2-20 바닥 트래킹, 2-21 인서트, 2-22·2-25 랙 포커스, 2-26 드론→푸시인→프리즈)를 컷표 `움직임`·`구도`·`전환` 칸과 영어 프롬프트에 옮긴다. 고정은 절반 이하.
3. **도현 대사 변경(1화 확정본과 맞춤):** "내 눈엔 찹쌀떡인데!" → **"내 눈엔 백설기인데!"**. 1화에서 Seedance가 "찹쌀떡"을 세 번 다 "찝쌀떡"으로 말해 사장님이 백설기로 바꿨다. 이 문서·장면 문서 v8·대사표 v8에 이미 고쳐 둠. 음절 수는 같다.
4. **태오 이어폰:** 2-02에 `small round foam-padded 1990s earphones, no remote, no in-ear buds`를 넣어 둠. 장면 문서 v9의 태오 컷 전부 같은 문구.
5. **길목(A) 장소 기준 컷:** `03_요소/장소기준/A_방배동길목_담벼락.png`(1화 도현 컷: 벽돌 담벼락 위 남학생들 + 은행나무), `A_방배동길목_은행나무길.png`(1화 태오 컷: 은행나무 길). A 공간의 모든 컷(2-01~2-12)에 `@Image (마지막 번호) = location reference: keep the brick wall, ginkgo trees and light; ignore the people in it`을 넣는다. 분식집(B)은 2-13을 먼저 뽑아 기준 컷으로.
6. 2-18 길이 여유 0은 서브가 4초로 뽑고 편집에서 줄이는 안 그대로.
