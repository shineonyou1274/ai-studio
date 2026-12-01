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
