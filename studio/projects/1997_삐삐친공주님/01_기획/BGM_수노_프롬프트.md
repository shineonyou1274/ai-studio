# BGM Suno 프롬프트 (2026-12-01, 사장님: "음악은 수노로")

Higgsfield 도구에는 Suno가 없다(모델 검색 결과 0건). **Suno 웹에서 사장님이 직접 만들고**, 나온 mp3를 `C:\Users\경남교육청\Desktop\1997_princess\bgm\` 에 넣어 주시면 제미나이가 듣고 평가하고 코덱스가 영상에 깐다.
(참고: 같은 방향으로 ElevenLabs Music 후보 2곡을 이미 뽑았다 — 같은 폴더 `A_터보풍_v2*.mp3`. 비교용으로만 쓴다.)

규칙: 실제 가수·그룹·곡 이름은 프롬프트에 넣지 않는다(저작권). "터보풍"은 아래 장르 설명으로 대신한다. 가사 없는 연주곡(Instrumental 켜기).

## 곡 A — 터보풍 메인 (오프닝·하굣길·코믹·도주)
- **Style of Music:**
  `1997 Korean eurodance, instrumental, 140 bpm, four-on-the-floor kick, bright bouncy synth lead, brass and orchestra hits, retro drum machine, catchy hook, cheerful with a bittersweet touch, no vocals`
- **Exclude styles:** `vocals, rap, modern trap, autotune, EDM drop, dubstep`
- **길이:** 60~90초. 아래 구성을 요청에 덧붙인다(Custom 모드 Lyrics 칸에 구조 태그만 적는다):
  ```
  [Instrumental]
  [Intro: 4 bars, drum machine and synth stab]
  [Main hook, bouncy synth lead]
  [Break: kick drops out, 2 bars]
  [Main hook returns, brass hits]
  [Short clean ending, last chord rings out]
  ```
- 만들 때 같은 프롬프트로 **2~3번** 뽑아 고른다(Suno는 한 번에 2곡). 후렴(훅)이 대사와 겹치지 않을 만큼 단순한 곡이 좋다.

## 곡 B — 아련 (회상·"그날 아침"·손수건 이후)
- **Style:** `1990s Korean ballad instrumental, lo-fi cassette warmth, soft electric piano, warm synth pad, slow tempo 70 bpm, nostalgic and tender, no vocals`
- **Exclude:** `vocals, drums heavy, EDM`
- 길이 45~60초, 끝맺음 깔끔하게.

## 곡 C — 반전·엔딩 (2화 마지막 세라 미소, 1화 엔딩 질문)
- **Style:** `uplifting 90s Korean pop instrumental, brighter version of a nostalgic ballad melody, driving beat 120 bpm, sparkling synths, triumphant and romantic, no vocals`
- **Exclude:** `vocals, dark, aggressive`
- 길이 30~45초. B와 같은 멜로디로 이어지면 좋다(Suno의 "Extend"로 B에서 이어 만들기).

## 효과음(BGM 아님)
치리릭(카세트 되감기), 풍선 터짐, 지퍼, 휘파람은 Suno가 아니라 효과음 라이브러리나 영상 클립 소리에서 쓴다. 필요하면 별도 지시.

## 사장님이 정할 것
- [ ] 곡 A를 Suno에서 뽑아 `bgm\` 폴더에 넣기(파일명 `A_수노_01.mp3` 식으로)
- [ ] 3곡 구성(A/B/C) 확정
- [ ] 엔딩(C)에만 노래를 넣을지(지금은 전부 가사 없음)

---
## 생성 계획 6곡 (사장님 승인: "수노는 5~6곡 정도 뽑아봐", 2026-12-01)
Suno MCP 연결 후 서브 클로드가 뽑는다. 곡마다 견적(크레딧)을 먼저 말하고, 승인된 6곡 범위 안에서만 만든다(재뽑기는 별도 확인).
| # | 곡 | 방향 | 길이 | 파일명 |
|---|---|---|---|---|
| 1 | A 터보풍 정통 | 위 곡 A 프롬프트 그대로(140 bpm, 신스 리드, 오케스트라 히트) | 60~90초 | A_수노_01 |
| 2 | A 터보풍 코믹·도주 | 곡 A보다 빠르게(150 bpm), 통통 튀는 신스·브라스, 도주/코믹 구간용 | 45초 | A_수노_02_코믹 |
| 3 | A 터보풍 아련 변주 | 같은 훅을 느리게 120 bpm, 약간 쓸쓸 — 반전 직전 | 45초 | A_수노_03_아련변주 |
| 4 | B 아련 | 위 곡 B(70 bpm 일렉피아노·패드) | 45~60초 | B_수노_01 |
| 5 | B 피아노 솔로 | 같은 분위기, 피아노만(카세트 질감) — 대사 많은 구간용 | 45초 | B_수노_02_피아노 |
| 6 | C 엔딩 | B 멜로디를 밝게(120 bpm, 반짝이는 신스), 깔끔한 끝맺음 | 30~45초 | C_수노_01 |
모두 가사 없음(Instrumental), 실제 가수·곡 이름 금지.

## 생성 결과 (2026-12-01, Suno v6, 서브 클로드가 MCP로 생성)
한 호출에 2곡씩 → A·B·C 각 2버전, 총 6곡. 다운로드는 월 20개 한도(남은 15)라 **사장님이 먼저 듣고 고른 곡만** 받는다.
| 곡 | 길이 | 곡 ID(suno.com/song/<ID>) |
|---|---|---|
| A 터보풍 ① | 74.8초 | 1f478ef1-9fe7-41f4-a4db-03b6d320b8f0 |
| A 터보풍 ② | 73.7초 | cd41a0a5-2499-472a-939d-2c6b04b9689e |
| B 아련 ① | 50.8초 | bce6c705-00b4-471c-a45e-835139d08cb0 |
| B 아련 ② | 50.8초 | 6e56c2b1-31f7-4393-9f23-7b5ed837d69a |
| C 엔딩 ① | 39.2초 | c61a29fa-8c98-46a9-821e-8ba76f247382 |
| C 엔딩 ② | 36.9초 | 27f8c80d-5b79-4760-b337-41f9555e2282 |
미생성: A 코믹·도주, A 아련 변주, B 피아노 솔로(필요하면 사장님 승인 후).

---
## 곡 D — 015B 풍, 주인공이 슬플 때 듣는 노래 (2026-12-01, 오픈코드 작성)
사장님 설명: "가사 유무는 중요하지 않다. 주인공이 슬플 때 듣는 노래처럼 흘러나오는 정도." 실제 그룹·곡 이름은 프롬프트에 넣지 않았다(스타일로만). 아직 생성하지 않았다. 생성은 서브 클로드가 MCP로 하고, 크레딧 견적은 먼저 사장님께 말한다(견적 숫자는 문서에 없음 → 확인 필요). Suno는 한 호출에 2곡이므로 가사 있는 버전 1호출, 가사 없는 버전 1호출이면 4곡이 나온다. 다운로드는 월 20개 한도(남은 15)라 들어 보고 고른 곡만 받는다.

### 입력칸 1 — Style of Music (영어, 378자·361자, 1000자 이하)
**가사 있는 버전:**
```
1990s Korean urban pop ballad, warm and mellow, laid-back mid-tempo groove around 78 bpm, nylon-string acoustic guitar arpeggios, Rhodes electric piano, soft saxophone fills, subtle fretless bass, brushed drums, gentle cassette tape warmth, intimate close-mic male vocal, restrained and wistful, late-night headphone feeling, snowy night mood, nostalgic and tender, clean ending
```
**가사 없는 버전** (Instrumental 켜기):
```
1990s Korean urban pop ballad instrumental, warm and mellow, laid-back mid-tempo groove around 78 bpm, nylon-string acoustic guitar arpeggios, Rhodes electric piano, soft saxophone carrying the melody, subtle fretless bass, brushed drums, gentle cassette tape warmth, late-night headphone feeling, snowy night mood, nostalgic and tender, no vocals, clean ending
```

### 입력칸 2 — Exclude styles
```
rap, EDM, trap, autotune, heavy drums, distorted guitar, screaming, belting, dance beat, brass fanfare, orchestral hits, upbeat
```

### 입력칸 3 — 길이·구조 태그 (Lyrics 칸 맨 위에 적는다)
길이 목표 **45~75초**(곡 A·B와 겹치지 않게 60초 안팎이 쓰기 좋다).
**가사 있는 버전** 구조 태그:
```
[Intro: 4 bars, nylon guitar and Rhodes, quiet]
[Verse]
(아래 가사 4줄)
[Chorus]
(아래 가사 4줄)
[Instrumental break: soft saxophone, 4 bars]
[Short clean ending, last chord rings out]
```
**가사 없는 버전** 구조 태그 (Lyrics 칸에 이 태그만):
```
[Instrumental]
[Intro: 4 bars, nylon guitar and Rhodes, quiet]
[Main melody: soft saxophone over Rhodes]
[Bridge: guitar arpeggios only, 4 bars]
[Main melody returns, softer]
[Short clean ending, last chord rings out]
```

### 입력칸 4 — 가사 (한국어, 8줄, 1화 이야기 = 빵점·안경·노을·혼자·귀찮은 하루의 슬픔, 직설은 피함)
```
[Verse]
노을 지는 골목 끝에서
오늘도 점수는 영이래
안경 너머로 보이는 하늘은
왜 이렇게 멀고 조용한지
[Chorus]
괜찮다고 말하긴 쉬워도
이어폰 속엔 나 혼자
오늘은 좀 귀찮은 하루
내일은 나아지겠지
```
메모: "빵점"은 "영"으로, "혼자 산다"는 "이어폰 속엔 나 혼자"로 돌려 썼다. 노래 속 화자가 세라의 속마음처럼 들리되 "슬프다"는 단어는 쓰지 않았다.

### 영상 용도 (컷 위치 제안)
- **가사 없는 버전**: 1화 회상 "그날 아침"(교무실, 편집본 약 0:29.8~0:40, 곡 B 자리). 담임·세라 대사가 있으므로 대사 구간은 -18dB로 덕킹. 곡 B를 대체하거나 곡 B와 비교용.
- **가사 있는 버전**: 이어폰으로 혼자 듣는 장면이 생길 때(대본에는 아직 없음). 1화 엔딩 직전은 곡 C·무음 계획(제미나이 BGM 배치)과 겹치므로 권하지 않는다. 쓰려면 2화 #3-2 어릴 적 사진 인서트(약 6초, 곡 B 자리)나 5화 "참는 눈물" 장면 앞뒤가 후보(5화 대본은 확인 필요).
- 사진·눈물 장면에서는 가사가 대사·내레이션과 겹치지 않도록 가사 없는 버전을 우선 쓴다.

---
# ~~가게 노래 2곡 v1~~ (폐기 — 아래 v2로 대체, 12/03 사장님) (2026-12-03, 사장님이 Suno로 직접) — 화면 속 라디오에서 나오는 가상 1997 히트곡
Custom 모드, **Instrumental 끔**(노래 있음). 곡마다 2번 생성(4곡). 고르지 말고 전부 `bgm\` 폴더에 `가게1_호출해줘_01.mp3`, `가게2_우산하나_01.mp3` 식으로 넣으면 제미나이가 고른다(실제 곡과 비슷하게 들리는지도 제미나이가 확인).

## 가게노래 ① 「호출해 줘」 — 분식집 라디오 (2·5·7화)
- **Title:** 호출해 줘
- (12/03 사장님: "뽕짝? 당시 유행 맞아? S.E.S.·핑클·룰라 느낌으로") → 가수 이름은 Suno에 넣지 않고(막힘·저작권) 그 결을 장르 말로 푼다. **곡마다 A·B 두 결을 1번씩** 뽑는다.
- **A (청량 걸그룹 — 그 시절 3인조 요정 걸그룹 결, 추천)** Style: `late 1990s Korean girl group dance pop, three female vocals with bright harmonies, 120 bpm, R&B tinged new jack swing groove, crisp drum machine, shiny synth bells and strings, sweet and innocent, catchy unison chorus, clean cassette era production`
- **B (혼성 레게 댄스 — 그 시절 혼성 그룹 결)** Style: `mid 1990s Korean mixed gender dance group, reggae dance groove, 100 bpm, offbeat synth skank, male rap verse and female sung chorus, bright synth brass, fun and catchy, cassette era production`
- **Exclude styles (공통):** `trot, ppongjjak, modern trap, autotune, EDM drop, English chorus, dubstep`
- **Lyrics:**
```
[Intro: synth brass stab, drum machine]

[Verse 1]
학교 앞 골목길 너를 기다려
주머니 속에서 울리는 내 맘
숫자 세 개로는 다 말 못 해도
오늘은 꼭 알아줬으면 해

[Pre-Chorus: harmonies]
동전 하나 남았어
떨리는 손끝으로

[Chorus]
호출해 줘, 호출해 줘
번호 하나 남겨 줘
공중전화 앞에서 동전 세며
너의 이름 기다려

[Verse 2]
쉬는 시간 종소리 달려가는 복도
네 뒷모습 찾느라 라면도 불어
친구들은 날 보고 날라리래
그래도 난 좋은걸

[Chorus]
호출해 줘, 호출해 줘
번호 하나 남겨 줘
공중전화 앞에서 동전 세며
너의 이름 기다려

[Outro: brass stab, short clean ending]
```

## 가게노래 ② 「우산 하나」 — 비 오는 밤 분식집 라디오 (4·5화)
- **Title:** 우산 하나
- **Style of Music:** `1997 Korean R&B ballad, male solo vocal, 72 bpm, electric piano, soft string pad, gentle drum machine, warm cassette tape saturation, tender and nostalgic, unspoken first love`
- **Exclude styles:** `modern pop production, autotune, rap, EDM, female vocals`
- **Lyrics:**
```
[Intro: electric piano, rain ambience]

[Verse 1]
비가 오던 날 문 앞에 서서
아무 말 없이 너를 기다렸어
젖은 어깨는 괜찮다며
웃어 보이던 너

[Chorus]
우산 하나면 돼
둘이 쓰기엔 좁아도
네가 울지 않게
내가 비를 맞을게

[Verse 2]
하고 싶은 말은 늘 목에 걸려
돌아서는 길엔 혼잣말만
언젠가 네가 알게 될까
몰라도 괜찮아

[Chorus]
우산 하나면 돼
둘이 쓰기엔 좁아도
네가 울지 않게
내가 비를 맞을게

[Outro: soft piano, last chord rings out]
```
메모: 486·8282 같은 이야기 숫자는 가사에 넣지 않았다. ②의 Verse 2는 "좋아해도 말 못 하는" 1997 정서.


---
# 가게 노래 v2 (2026-12-03 사장님 방향: "015B·피노키오 느낌 발라드") — v1 「호출해 줘」「우산 하나」 대체
가수·곡 이름은 Suno에 넣지 않는다. 가사·제목도 실제 곡과 겹치는 표현을 쓰지 않았다(오리지널).
Custom 모드, Instrumental 끔. 곡마다 2번 생성. 파일: `가게1_막내_01.mp3`, `가게2_하지못한말_01.mp3` → `bgm\` 폴더.

## ① 「막내라고 부르던 너」 — 서정 신스 팝 발라드 (분식집 라디오, 2·5·6화 / 486 꼬리)
- **Style of Music:** `1990s Korean pop ballad, 90s retro synth-pop, warm electric piano, Rhodes, soft acoustic guitar, airy synth pad, nostalgic, sentimental, clear emotional male vocal, gentle drum machine, 84 bpm, vintage K-pop`
- **Exclude styles:** `trot, ppongjjak, modern pop, autotune, EDM, rap, rock guitar solo`
- **Lyrics:**
```
[Intro: Rhodes, soft synth pad]

[Verse 1]
골목 끝 가로등 아래서
넌 아직도 날 오빠라 불러
어릴 적 사진 속 웃음 그대로
아무것도 모르는 얼굴로

[Pre-Chorus]
한 걸음 다가서면
멀어질까 봐

[Chorus]
친구라는 이름 뒤에 숨어
오늘도 말하지 못했어
네가 웃으면 그걸로 됐다고
나 혼자 그렇게 믿어

[Verse 2]
라디오에 몰래 보낸 사연
이름 대신 숫자만 적었어
네가 듣고 있을지 몰라도
그냥 그걸로 좋아

[Chorus]
친구라는 이름 뒤에 숨어
오늘도 말하지 못했어
네가 웃으면 그걸로 됐다고
나 혼자 그렇게 믿어

[Bridge]
언젠가 시간이 흘러
이 골목이 사라져도

[Final Chorus]
친구라는 이름 뒤에 숨어
끝내 말하지 못한 말
네가 웃으면 그걸로 됐다고
지금도 그렇게 믿어

[Outro: Rhodes, slow fade]
```

## ② 「끝내 하지 못한 말」 — 록 발라드 (4화 끝 → 5화 구출, 8화 486 정답 몽타주)
- **Style of Music:** `1990s Korean rock ballad, emotional power ballad, dramatic piano intro, soaring electric guitar solo, soaring high-pitched male vocal, husky and passionate, nostalgic 90s K-rock, orchestral strings, 68 bpm, final chorus key change`
- **Exclude styles:** `trot, ppongjjak, modern pop, autotune, EDM, rap, metal screaming`
- **Lyrics:**
```
[Intro: dramatic piano, rain]

[Verse 1]
비에 젖은 어깨로 문 앞에 섰지
아무 말도 할 수가 없었어
떨리는 너의 숨소리만
어둠 속에 들려와

[Pre-Chorus]
괜찮다고 말해 줄 걸
그 한마디가 왜 그리 어려웠는지

[Chorus]
사랑한단 말 대신
네 곁에 서 있을게
너는 몰라도 돼
그래도 난 여기 있을게

[Verse 2]
몰래 두고 온 작은 마음들
누가 한 건지 몰라도 좋아
네가 다시 웃을 수만 있다면
그걸로 충분해

[Chorus]
사랑한단 말 대신
네 곁에 서 있을게
너는 몰라도 돼
그래도 난 여기 있을게

[Guitar Solo]

[Bridge: strings building]
시간이 흘러 우리 어른이 되면
오늘 이 밤을 기억할까

[Final Chorus: key change, high and powerful]
사랑한단 말 대신
네 곁에 서 있을게
끝내 하지 못한 말
가슴에 묻어 둘게

[Outro: solo piano, last note rings]
```
메모: 두 곡 다 "좋아해도 말 못 하는" 1997 정서(구성안 v4). ①은 친구·막내 사이의 망설임(도현 라디오 사연과 걸침), ②는 몰래 챙기는 마음(태오 실과 걸침). 486 같은 숫자는 직접 쓰지 않았다.


## ③ 「삐삐 쳐 줘」 — 90년대 걸그룹 댄스 (v1 「호출해 줘」를 살려 제목·후렴 변경, 12/03 사장님 "호출해 줘는 어색, 삐삐 쳐 줘")
쓰는 곳: 낮 분식집·하굣길 코믹(2화 도현이 볼륨 올릴 때, 3·7화 매점 질주). 발라드 ①②는 감정 장면.
- **Style of Music:** 위 v1의 A(청량 걸그룹) 또는 B(혼성 레게 댄스) 그대로. 둘 다 1번씩.
- **Exclude styles:** `trot, ppongjjak, modern trap, autotune, EDM drop, English chorus, dubstep`
- 파일: `가게3_삐삐쳐줘_A01.mp3`, `_B01.mp3`
- **Lyrics:**
```
[Intro: synth brass stab, drum machine]

[Verse 1]
학교 앞 골목길 너를 기다려
주머니 속에서 울리는 내 맘
숫자 세 개로는 다 말 못 해도
오늘은 꼭 알아줬으면 해

[Pre-Chorus: harmonies]
동전 하나 남았어
떨리는 손끝으로

[Chorus]
삐삐 쳐 줘, 삐삐 쳐 줘
번호 하나 남겨 줘
공중전화 앞에서 동전 세며
너의 호출 기다려

[Verse 2]
쉬는 시간 종소리 달려가는 복도
네 뒷모습 찾느라 라면도 불어
친구들은 날 보고 날라리래
그래도 난 좋은걸

[Chorus]
삐삐 쳐 줘, 삐삐 쳐 줘
번호 하나 남겨 줘
공중전화 앞에서 동전 세며
너의 호출 기다려

[Outro: brass stab, short clean ending]
```

## ② v2 「끝내 하지 못한 말」 — 사장님 가져온 록 발라드 프롬프트를 고친 판 (12/03) · 위 ②를 대체
고친 이유: (1) 후렴 "사랑과 우정 사이"는 실제 곡 제목·후렴 그대로, 첫 줄 "머리를 쓸어올리는"도 실제 곡 첫 소절 → 저작권·표절 위험이라 바꿈. (2) 가사 속 ( ) 지시문은 Suno가 노래로 부를 수 있어 [ ] 태그 안으로 옮김. (3) 마지막 "오늘 밤 전부 고백할게"는 1997 정서(말 못 함)와 반대라 "가슴속에만"으로. (4) 첫 줄을 세라 안경 손짓으로 바꿔 우리 이야기에 붙임. 스타일·구조·전조·떼창은 그대로.
- **Style:** `early 1990s Korean rock ballad, 90s power ballad, emotional piano intro, clean chorus electric guitar, dramatic build-up, soaring distortion guitar solo, anthemic sing-along chorus, passionate high-pitched male tenor vocal, raw belting, orchestral strings, nostalgic vintage analog`
- **Exclude:** `upbeat, funky, slap bass, synth-pop, EDM, hip-hop, trap, R&B riffs, auto-tune, whisper vocal, cheerful, modern K-pop, lo-fi, trot`
- **Lyrics:**
```
[Intro: melancholic acoustic piano, soft clean electric guitar arpeggio, slow and emotional]

[Verse 1: gentle narrative male vocal, sparse accompaniment]
창밖엔 비가 내리고 넌 아무 말 없네
안경을 고쳐 쓰는 너의 그 손짓에
내 마음은 또다시 무너져 내리는데
넌 그저 오빠라 부르며 웃고만 있네

[Pre-Chorus: bass and snare enter, building tension]
더 이상은 숨길 수가 없는데
이러면 안 된다고 다짐해 봐도

[Chorus: explosive 90s rock ballad drums, heavy guitar chords, soaring strings, anthemic sing-along]
막내라는 이름 뒤에 아슬아슬한 거리에서
나는 오늘도 너를 바라보며 울고 있어
한 걸음만 다가서면 무너질까 봐
터질 것 같은 내 마음을 너는 알까, 오오오

[Guitar Solo: weeping 90s rock guitar, dramatic and passionate]

[Bridge: only piano and raw emotional vocal]
차라리 너를 몰랐다면 좋았을까
이젠 돌아갈 수 없는 걸 아는데

[Drum Fill: heavy build-up]

[Final Chorus: key change higher, maximum vocal power, raspy high notes, stadium sing-along]
막내라는 이름 뒤에 지독한 그리움 속에서
오늘도 끝내 하지 못한 그 한마디
네가 웃을 수 있다면 그걸로 된 거야
가슴속에만 외칠게, 사랑해

[Outro: slowing down, lingering electric guitar note, soft piano fade out]
```

## ② v3 — 목소리 맑게 (12/03 사장님: "너무 허스키해, 서정적인 발라드인데")
원인: 스타일·태그의 `raw belting`, `raspy high notes`, `husky`, `maximum vocal power`, `distortion`, `stadium`이 쉰 목소리·록 창법을 끌어옴. → 맑고 부드러운 미성 + 서정 발라드로 바꾸고, 쉰 소리를 제외 칸에 명시. 가사 본문은 v2 그대로, [ ] 태그만 교체.
- **Style:** `1990s Korean lyrical ballad, emotional piano ballad with soft rock band, clean warm male tenor vocal, smooth and clear tone, tender and sincere, gentle falsetto on high notes, clean electric guitar arpeggios, melodic electric guitar solo, lush orchestral strings, dramatic but gentle build-up, key change final chorus, nostalgic analog warmth`
- **Exclude:** `husky, raspy, gravelly, hoarse, growl, belting, screaming, shouting, distortion, heavy rock, metal, upbeat, funky, EDM, hip-hop, trap, auto-tune, whisper vocal, modern K-pop, lo-fi, trot`
- 태그 교체:
  - `[Chorus: full band enters, warm strings, clear soaring vocal, sing-along melody]`
  - `[Guitar Solo: melodic clean electric guitar, singing tone, not distorted]`
  - `[Bridge: only piano and soft tender vocal]`
  - `[Drum Fill: gentle build-up]`
  - `[Final Chorus: key change higher, clear and sweet high notes, soft falsetto touches, strings swell]`
  - Intro·Verse·Pre-Chorus·Outro 태그는 v2 그대로.

## ① v3 「막내라고 부르던 너」 — 맑은 서정 발라드 (12/03 사장님: "015B 실패, ①도 ② v3처럼 맑게")
②보다 가볍게: 록 밴드 클라이맥스 없이 피아노·어쿠스틱 기타·스트링, 미디엄 템포. 가사 본문은 ① v2 그대로.
- **Style:** `1990s Korean lyrical ballad, medium tempo 80 bpm, warm acoustic piano, soft acoustic guitar, gentle Rhodes, light strings, soft drum brush, clean warm male tenor vocal, smooth and clear tone, tender and sincere, gentle falsetto, nostalgic analog warmth, radio ballad`
- **Exclude:** `husky, raspy, gravelly, hoarse, belting, screaming, distortion, rock guitar solo, heavy drums, upbeat, EDM, hip-hop, trap, auto-tune, modern K-pop, lo-fi, trot`
- 태그: `[Intro: warm piano and soft acoustic guitar]` / `[Verse 1: gentle narrative vocal, sparse]` / `[Pre-Chorus: strings enter softly]` / `[Chorus: full warm arrangement, clear melodic vocal]` / `[Verse 2: soft brush drums join]` / `[Bridge: only piano and tender vocal]` / `[Final Chorus: slight key lift, soft falsetto touches, strings swell]` / `[Outro: piano alone, slow fade]`

## ④ 「오빠 동생 사이」 — 사장님이 만든 인디 록 곡을 고친 판 (12/03) = **도현 테마**
고친 이유: (1) ( ) 지시문은 노래로 불릴 수 있어 [ ]로. (2) "오늘 밤엔 전부 다 말할래"는 1997 정서(말 못 함)와 반대 → 끝내 말 못 하는 쪽으로. (3) `lo-fi, bedroom pop, dream pop`은 2010년대 말이라 1997 라디오에 안 맞음 → 그 시절 실제로 있던 **90년대 후반 한국 모던 록(홍대 인디 초창기)**으로 바꿈. (4) "맑게" 요청대로 `vocal distortion`, `saturation` 뺌.
쓰는 곳: 도현 실. 8화 라디오에서 도현 사연이 읽힌 뒤 "신청곡"으로 흘러나옴. 2·5화 도현이 혼자 있는 짧은 순간에도.
- **Style:** `late 1990s Korean modern rock, early Hongdae indie, warm chorus electric guitar with spring reverb, jangly guitar strumming, laid-back drums, muted bassline, clean boyish male vocal, conversational and warm, nostalgic, romantic, vintage analog tape`
- **Exclude:** `husky, raspy, vocal distortion, heavy distortion, screaming, EDM, hip-hop, trap, auto-tune, modern K-pop, trot`
- **Lyrics:**
```
[Intro: warm electric guitar with spring reverb, soft tape hiss, laid-back tempo]

[Verse 1: intimate conversational male vocal, close to the mic]
우리는 그저 친한 오빠 동생 사이였지
아무 생각 없이 웃고 떠들어도 좋았어
그런데 요즘 너를 볼 때마다
나는 자꾸만 다른 생각을 하게 돼

[Chorus: warm chorus guitar strumming, synth pad swells, nostalgic and earnest]
친구라는 말은 이제 나한테 너무 작아
네 옆자리를 다른 사람한테 주기 싫어졌어
조금 어색해져도 난 상관없는데
오늘도 결국 웃기만 하고 돌아섰어

[Verse 2: laid-back rhythm, muted bass]
언제부터였을까, 네가 자꾸 예뻐 보이고
집에 가는 길에 괜히 한 번 더 뒤돌아보게 돼
이런 내 맘을 넌 아마 전혀 모르겠지
알게 되면 넌 어떤 얼굴로 날 쳐다볼까

[Bridge: single reverberating electric guitar and quiet vocal]
내가 널 좋아해도 될까
조금 더 가까이 가도 될까
다 망쳐버릴까 봐 겁이 나기도 하지만
나랑 아니면 너도 재미없잖아

[Guitar Solo: lyrical vintage electric guitar, light overdrive, lots of reverb]

[Outro: slowing down, warm tape hiss, lingering guitar chord]
```

## ② v4 — 청춘 드라마 OST로 (12/03 사장님: "태오 노래 너무 허스키, 청춘드라마엔 안 어울림")
원인: `rock ballad`, `power ballad`, `guitar solo`, `tenor` 같은 말만 있어도 Suno는 성인 록 보컬(쉰 목소리)을 고른다. → 록 단어를 전부 빼고 **"청춘 드라마 OST, 소년 같은 맑은 목소리"**로 장르 자체를 바꾼다. 가사 본문은 그대로.
- **Style:** `1990s Korean youth drama OST ballad, young boyish male vocal, light airy and clear voice, sweet and pure tone, soft head voice on high notes, sincere, piano and strings, soft acoustic guitar, gentle drums, emotional build-up, key change final chorus, nostalgic, innocent first love`
- **Exclude:** `husky, raspy, gravelly, hoarse, deep voice, mature voice, belting, rock, power ballad, guitar solo, distortion, screaming, EDM, hip-hop, trap, auto-tune, modern K-pop, trot`
- 가사 맨 위 첫 줄에 추가: `[Vocal: soft young male voice, clear and airy, no rasp]`
- 태그 교체: `[Guitar Solo …]` → `[Instrumental Break: piano and strings carry the melody]`, `[Drum Fill …]` → `[Build-up: strings rise gently]`, `[Final Chorus: key change, clear high head voice, strings swell]`
- 그래도 쉰 목소리면: (a) Style 맨 앞에 `teenage boy vocal, 18 years old` 추가, (b) 마음에 드는 목소리 결과가 하나라도 나오면 그 곡으로 Suno **Persona**를 만들어 같은 목소리로 다시 생성.

## 곡 B v4 「모르는 척해 줘」 — 심심함 고친 판 (12/03 사장님: "노래가 너무 심심해")
심심했던 이유: 피아노·브러시 드럼만 있고, 귀에 남는 **후렴 훅·전주 리프·간주 솔로**가 없었다. → 90년대 히트 발라드의 장치(외워지는 피아노 리프, 제목을 반복하는 후렴, 신스 스트링 히트, 색소폰 간주, 여성 코러스, 마지막 전조)를 넣고 템포를 올림. 목소리는 맑게 유지.
쓰는 곳: 어린 시절 회상, 분식집 라디오(잔잔한 날), 매 화 486 꼬리 인트로(전주 리프 2마디).
- **Style:** `1990s Korean pop ballad hit, 88 bpm, memorable piano riff intro, catchy title hook chorus, DX7 electric piano, synth strings, punchy drums with big reverb snare, warm bass, alto saxophone solo, female backing vocals oohs, clear young male vocal, soft and bright, sweet and earnest, emotional build-up, key change final chorus, radio hit, nostalgic`
- **Exclude:** `husky, raspy, belting, screaming, rock distortion, lo-fi, bedroom pop, modern K-pop, EDM, hip-hop, trap, auto-tune, trot`
- **Lyrics:**
```
[Intro: memorable piano riff, synth strings, 4 bars]

[Verse 1: clear young male vocal, light drums]
골목 끝 가로등 아래서
넌 아직도 날 오빠라 불러
어릴 적 사진 속 웃음 그대로
아무것도 모르는 얼굴로

[Pre-Chorus: drums build, female backing vocals oohs]
한 걸음 다가서면
멀어질까 봐 겁이 나

[Chorus: full band, catchy hook, strings hits]
모르는 척해 줘, 내 맘 들켜도
오늘처럼 웃어 줘, 아무 일 없는 듯
모르는 척해 줘, 그게 더 좋아
네 곁에 있을 수만 있다면

[Verse 2: groove continues]
라디오에 몰래 보낸 사연
이름 대신 숫자만 적었어
쉬는 시간 종소리 울릴 때마다
괜히 네 교실 쪽을 봐

[Pre-Chorus: drums build, female backing vocals oohs]
한 걸음 다가서면
멀어질까 봐 겁이 나

[Chorus: full band, catchy hook, strings hits]
모르는 척해 줘, 내 맘 들켜도
오늘처럼 웃어 줘, 아무 일 없는 듯
모르는 척해 줘, 그게 더 좋아
네 곁에 있을 수만 있다면

[Saxophone Solo: emotional alto sax, 8 bars]

[Bridge: piano and vocal, soft]
언젠가 시간이 흘러
이 골목이 사라져도

[Final Chorus: key change up, female backing vocals, bigger strings]
모르는 척해 줘, 내 맘 들켜도
오늘처럼 웃어 줘, 아무 일 없는 듯
모르는 척해 줘, 끝내 말 못 해도
네 곁에 있을 수만 있다면

[Outro: piano riff returns, fade]
```

## 곡 B v5 — 잔잔하되 귀에 남게 (12/03 사장님: "잔잔한 거 필요하다며, 잔잔한 거 맞아?")
v4는 심심함을 고치려다 너무 신나졌다(88bpm·센 드럼·색소폰). 곡 B가 실제로 쓰이는 곳은 ① 486 꼬리 전주 2마디(4~6초) ② 5화 어린 시절 회상 15~20초 ③ 비 오는 밤·조용한 분식집 라디오 — 전부 **조용한 순간**이다. 그래서 **빠르기·드럼은 잔잔하게, 대신 귀에 남는 피아노 전주와 후렴 멜로디**로 심심함을 푼다. 가사는 v4 그대로, 태그의 `[Saxophone Solo]` → `[Interlude: piano riff and strings]`.
- **Style:** `1990s Korean soft ballad, 74 bpm, memorable music box like piano riff intro, gentle catchy chorus melody, warm electric piano, soft synth strings, light drums, female backing vocals oohs, clear young male vocal, soft and bright, tender and innocent, nostalgic first love, subtle key change final chorus`
- **Exclude:** `husky, raspy, belting, saxophone, heavy drums, rock, upbeat, lo-fi, bedroom pop, modern K-pop, EDM, hip-hop, auto-tune, trot`

## 곡 B v6 — 1997 라디오 히트 발라드 결 (12/03 사장님 제안: 그 해 유행한 남자 솔로 발라드 스타일)
판단: 사장님이 가져온 ①(90년대 후반 감성 발라드)은 **1997 그대로라 채택**. ②(2010년대 고음 발라드)는 시대가 안 맞아 쓰지 않음. 예시 가사는 실제 곡 제목 문구가 들어 있고 이별·후회 이야기라 쓰지 않고, 우리 가사 「모르는 척해 줘」를 그 구조(담담한 1절 → 터지는 후렴)에 얹음. 곡 B 용도(486 꼬리 전주, 회상, 조용한 라디오)에는 **전주 피아노와 담담한 1절**이 쓰이고, 후렴의 고음은 라디오가 본곡으로 열리는 순간에 쓴다.
- **Style:** `late 1990s Korean ballad, 1997 radio hit, emotional clear male vocal, sweet slightly nasal tone, acoustic piano, warm string arrangement, nostalgic pop ballad, slow tempo 72 bpm, calm narrative verses, dramatic chorus buildup, soaring clear high notes, memorable piano intro melody`
- **Exclude:** `husky, raspy, gravelly, screaming, rock, saxophone, EDM, hip-hop, auto-tune, modern K-pop, 2010s ballad, trot`
- 팁(사장님 자료): 1절+후렴까지 먼저 만들고 마음에 드는 것을 Extend로 브리지·마지막 후렴 이어 붙이기.
- **Lyrics:**
```
[Intro: soft emotional piano melody, memorable, 4 bars]

[Verse 1: calm narrative male vocal, low register, piano only]
골목 끝 가로등 아래서
넌 아직도 날 오빠라 불러
어릴 적 사진 속 웃음 그대로
아무것도 모르는 얼굴로

[Pre-Chorus: building tension, strings entering]
한 걸음 다가서면
멀어질까 봐 겁이 나

[Chorus: emotional climax, soaring clear high notes, full strings]
모르는 척해 줘, 내 맘 들켜도
오늘처럼 웃어 줘, 아무 일 없는 듯
모르는 척해 줘, 그게 더 좋아
네 곁에 있을 수만 있다면

[Verse 2: calm, light drums join]
라디오에 몰래 보낸 사연
이름 대신 숫자만 적었어
쉬는 시간 종소리 울릴 때마다
괜히 네 교실 쪽을 봐

[Pre-Chorus: building tension, strings]
한 걸음 다가서면
멀어질까 봐 겁이 나

[Chorus: emotional climax, soaring clear high notes, full strings]
모르는 척해 줘, 내 맘 들켜도
오늘처럼 웃어 줘, 아무 일 없는 듯
모르는 척해 줘, 그게 더 좋아
네 곁에 있을 수만 있다면

[Bridge: dramatic pause, piano and tender vocal]
언젠가 시간이 흘러
이 골목이 사라져도

[Final Chorus: key change, strongest clear high notes, grand strings]
모르는 척해 줘, 내 맘 들켜도
오늘처럼 웃어 줘, 아무 일 없는 듯
모르는 척해 줘, 끝내 말 못 해도
네 곁에 있을 수만 있다면

[Outro: piano intro melody returns, fade]
```
