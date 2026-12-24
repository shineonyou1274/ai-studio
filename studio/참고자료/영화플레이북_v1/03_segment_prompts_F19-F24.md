# 03_segment_prompts_F19-F24.md — STAGE 3: 세그먼트 프롬프트 (문법·검증·고도화)

> ⭐ 표기는 「제로」 제작에서 사용자가 확정한 조건/방식. 산출물: 제출용 `SEG-XXX.txt` 정본 + 뷰어 HTML.

---

## F19. 블록 문법 (Seedance 2.0 세그먼트 표준 구조)

```
SCENE CONTEXT → ACTIVE REFERENCES(@태그: 서술. 100% matches the reference.)
→ USAGE NOTE(reference-only, NOT start/first-frame) → LOCATION MAP
→ FIRST FRAME / BLOCKING → FORMAT MODE → OPTICS → CAMERA → ACTION(타임코드 구간별)
→ PERFORMANCE → PHYSICS → LIGHTING → COLOR GRADE → AUDIO → STYLE
→ OUTPUT SETTINGS → POSITIVE LOCKS
```

- 레퍼런스는 API 파라미터로 별도 전달되므로 프롬프트 본문의 "참조 안내" 텍스트는 최소화(자수 초과 시 최우선 삭제 대상).
- 첨부 슬롯 번호는 배치 전체에서 고정(세그먼트마다 바뀌면 제출 시 오배선).
- ⭐멀티샷이 아니라 **단일 연속 샷(oner)**을 원하면 "one unbroken continuous camera move only, the camera never cuts"를 FORMAT MODE와 POSITIVE LOCKS 양쪽에 명시. (멀티샷은 `multi_prompt`, 비용이 다르다 — 승인 전 get_cost 재확인.)

## F20. 포지티브 락 원칙

- ⭐**규칙은 완성된 문장으로 직접 기술** — `[BLOCK_NAME]` 참조는 모델이 읽지 않는다. 수치 인라인("dutch tilt exactly 32°", "held through the shot").
- **부정문 금지**: "never holds still" → "stays in continuous flight"로 뒤집는다.
- ⭐**공간 관계는 당연해 보여도 문장으로**: inside/outside, in front of/behind를 명시하지 않으면 모델이 임의로 정한다("드론은 항상 캐노피 바깥, 유리가 항상 인물과 드론 사이").
- 실루엣·거대 물체는 "읽을 수 있는 함체/형태 디테일, 형체 없는 덩어리 금지"급 서술로 정체성 부여.
- 방향성 락: 페이드·이동의 방향("bottom to top, never reversing"), 이벤트 시각("exactly at 15.0s").

## F21. 자수·산술 게이트 (제출 전 프로그램 전수 검사)

1. **자수 상한**: Seedance 2.0 = 5,000자. 제출 정본은 여유 두고 ≤4,900자.
2. ⭐**문자수는 유니코드 코드포인트 기준**(`[...str].length`) — bash `wc -c`(바이트)는 한글 때문에 오탐(5,041바이트=4,899자 실측).
3. **압축 우선순위**: ①ACTIVE REFERENCES/USAGE NOTE 중복 안내 삭제 ②OPTICS/PHYSICS/LIGHTING/STYLE 산문 축약. **대사·ACTION 타임코드·POSITIVE LOCKS·SCALE LOCK·페이드아웃 문장은 불가침.** 새 포맷 도입 시 첫 초안이 상한을 크게 넘는 것은 정상 — 서술 블록만 반복해서 깎는다.
4. **게이트 항목**: 자수 상한 · 대사 원문 일치 · 음성 태그 존재 · IP 토큰 0건 · 페이드아웃 문장 존재 · (한글 대사) 이스케이프 왕복 검증.
5. 문서 원본(연출 지문 풍부)과 제출용 트림본은 **2트랙 분리 관리**(`text/roundN_submit/SEG-XXX.txt`).

## F22. 카메라 고도화 패스 (일괄 리라이트 규약)

- 실행 전 **원본 폴더 통째 백업**(`_pre_camera/`).
- CAMERA/OPTICS 블록만 재작성: 이동 속도/이징 물리 · 동기절("motivated by…") 강제 · 패럴랙스 레이어링 · 아크/크레인 기하 · 매치컷 아웃포인트 · 랙포커스 타이밍 · 핸드헬드 마이크로 진폭.
- 완료 후 **결정적 게이트**: 보호 블록(ACTION·대사·락) 바이트 단위 동일성, 자수 상한, 더치 각도 범위(30~45°) 신구 대조 → 전수 PASS 후 뷰어 재동기화.

## F23. VO 타이밍·음성 3규칙

- **발화 속도 상한 초당 5.5음절** — 대사 음절수÷5.5 = 최소 소요 초(쉼표·말줄임 별도 가산).
- ⭐**3규칙(전 세그먼트 소급)**: ①배우 녹음을 음성 레퍼런스로 등록, 대사 있는 전 컷 필수 첨부 ②대사 종료 후 1~2초 버퍼(인서트/브릿지) ③모든 세그먼트 하드컷 금지, 페이드아웃 종료(정확히 세그먼트 끝에 무음 도달).
- 이어붙는 중간 세그먼트는 페이드 대신 "사운드 베드 마지막 프레임까지 유지"(무음 딥이 컷 티의 주범).
- 보이스클론 모순 금지: "피치까지 정확히 클론"+"반 옥타브 낮게"는 공존 불가 — 클론은 음색·호흡·페이싱으로 고정, 톤은 연기 지시로 분리.
- ⭐발화 언어 락: 인물 발화는 예외 없이 프로젝트 언어(한국어). 대사 없는 컷에도 "혹시 발화가 생기면 한국어만" 명시 권장.
- 음성 자산은 `audio/voice_refs/`에 표준 파일명으로 분리 보관, `@voice_xxx` 태그 등록.

## F24. 제출 정본·뷰어

- 세그먼트 카드 뷰어 HTML에 정본 프롬프트 임베드 + ⭐**복사 버튼**(클립보드) — 삽입 스크립트의 재실행 가드는 유니크 마커로(`function xxx` 존재 여부 — 버튼 속성 문자열과 겹치면 스크립트 정의가 스킵되는 실측 버그).
- 동일 파일을 다루는 다중 위임은 **병렬 금지, 순차**(쓰기 경합). div 밸런스·바이트 일치 자체 검증.
- 미생성 세그먼트(챕터카드·후반 리타임)는 사유 블록으로 구분 표기.
