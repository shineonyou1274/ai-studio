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
# 가게 노래 2곡 (2026-12-03, 사장님이 Suno로 직접) — 화면 속 라디오에서 나오는 가상 1997 히트곡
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
