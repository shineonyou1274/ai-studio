# 검수·편집 스크립트

Python 3.10 이상, `opencv-python`, `numpy`, `Pillow`, `imageio-ffmpeg`를 준비하세요. `ffmpeg`가 PATH에 있으면 우선 사용하고, 없으면 `imageio-ffmpeg`의 바이너리를 사용합니다. OpenCV Haar cascade를 쓸 수 있으면 얼굴을 검출하고, 검출 라이브러리가 없거나 얼굴을 못 찾으면 기본값으로 화면 중앙 정사각형을 비교 시트에 넣습니다(`--fallback error`로 대신 건너뛸 수 있음). 고정 크롭은 얼굴 위치를 보장하지 않습니다. 검수 시트는 얼굴 일치 판정이 아니라 사람이 비교할 자료입니다.

결과는 프로젝트 폴더 바깥 임시 폴더에 지정하세요. 아래 예시는 PowerShell 기준입니다.

```powershell
$tmp = Join-Path $env:TEMP '1997_review'
New-Item -ItemType Directory -Force $tmp | Out-Null
```

## 얼굴 비교 시트

```powershell
python .\face_compare.py ..\..\03_요소\참조그림\30677.png 'C:\Users\경남교육청\AppData\Local\Temp\o3\G1.mp4' "$tmp\G1_faces.jpg"
```

기본 샘플 간격은 0.5초이며 JPG는 기본 500KB 이하로 축소·압축합니다. 지정 시각만 비교하려면 `--times 0 1.5 3`을 추가하세요.

## 프레임 시트

```powershell
python .\frame_sheet.py 'C:\Users\경남교육청\AppData\Local\Temp\o3\G1.mp4' "$tmp\G1_frames.jpg"
```

`--interval 0.5`, `--columns 4`, `--thumb-width 240`으로 간격·열 수·썸네일 폭을 바꿀 수 있습니다.

## 음량 지도

```powershell
python .\loudness_map.py "$tmp\audio.csv" .\voice.mp3 .\bgm.mp3
```

0.5초 구간별 EBU R128 momentary LUFS, 샘플 피크 dBFS, 무음 여부를 BOM 없는 UTF-8 CSV로 기록합니다. 무음 기본 기준은 -60dBFS(피크) 또는 R128 무음입니다. `--silence-db -55`로 조정할 수 있습니다.

## BGM 덕킹 믹스

효과음 목록 CSV는 `file,start_sec,volume_db,duration_sec` 머리글을 씁니다. `file`은 CSV 파일 위치 기준 상대 경로도 됩니다. 음량은 원본 대비 dB이며, 길이를 생략하면 0.5초로 봅니다.

```powershell
python .\mix_duck.py .\edit.mp4 .\bgm.mp3 "$tmp\mix.mp4" --dub .\dub.mp3 --sfx-csv .\sfx.csv
```

대사 구간은 기본 10dB, 효과음 구간은 기본 8dB 낮추며 60ms 램프로 오르내립니다. `--duck-dialogue-db 12 --duck-sfx-db 8`로 조정할 수 있습니다. 입력 편집본 오디오는 출력에 연결하지 않습니다. 영상은 스트림 복사하고 오디오는 AAC로 인코딩합니다.

## 자막 점검

```powershell
python .\subtitle_check.py .\captions.srt --output "$tmp\subtitle_issues.csv"
```

기본 기준은 줄당 14자, 1~6초 노출, 초당 12자, 한 블록 2줄입니다. 의미 단위 검사는 조사·관형어가 줄 끝에 남는 경우를 휴리스틱으로 표시하므로 CSV를 사람이 확인하세요. 지적이 하나 이상이면 종료 코드 1, 없으면 0입니다.

## 경로·실행 로그

출력 경로는 매번 인수로 지정합니다. ffmpeg를 부르는 스크립트는 실행 로그에 `EXIT 0`을 출력해야 성공으로 판단할 수 있습니다. 생성된 JPG·CSV·믹스 파일은 임시 폴더에 보관하세요.
