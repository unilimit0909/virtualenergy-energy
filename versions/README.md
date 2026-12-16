# Virtual Energy — Energy 홈페이지 버전 보관함

이 폴더는 Energy 홈페이지의 여러 버전을 **서로 다른 독립 HTML 파일**로 보존합니다.

| 버전 | 경로 | 특징 |
| --- | --- | --- |
| v1 · Original | [v1-original/index.html](./v1-original/index.html) | 기존 xEMS · VPP · ADS 중심 홈페이지의 원본 사본 |
| v2 · MRC-EMS | [v2-mrc-ems/index.html](./v2-mrc-ems/index.html) | 기존 홈페이지 구조를 유지하며 MRC-EMS · xEMS · Secure EMS 중심으로 개편 |
| v3 · EMS First | [v3-ems-first/index.html](./v3-ems-first/index.html) | 사용자가 제공한 Device-to-Grid 독립 HTML 시안 · 자원별 EMS/보안 데모 |
| v4 · Device to Grid | [v4-device-to-grid/index.html](./v4-device-to-grid/index.html) | v3 내용을 다듬은 버전 · 단선결선도·배전반 모티프, Pretendard/Archivo 글꼴, 직접 그린 선 아이콘, 게이지·표시등 데모 |
| v5 · Virtual Energy City (Virtual City의 에너지 지구) | [v5-energy-city/index.html](./v5-energy-city/index.html) | Virtual City 안에서 Energy Lab이 사업을 펼치는 구역을 게임형 아이소메트릭 지도로 표현. v4 홈페이지에 내장되어 서로 연결됨 · 건물 클릭 시 자원별 EMS·이상탐지 데모, Lv.1 집 안 가전별 보기, 레벨 필터, EMS·보안·디지털 트윈 모드, 낮밤 시간 흐름 |

## 브라우저 미리보기 (GitHub Pages가 main 루트로 활성화된 경우)

- v1: https://unilimit0909.github.io/virtualenergy-energy/versions/v1-original/
- v2: https://unilimit0909.github.io/virtualenergy-energy/versions/v2-mrc-ems/
- v3: https://unilimit0909.github.io/virtualenergy-energy/versions/v3-ems-first/
- v4: https://unilimit0909.github.io/virtualenergy-energy/versions/v4-device-to-grid/
- v4 (English): https://unilimit0909.github.io/virtualenergy-energy/versions/v4-device-to-grid/en/
- v5: https://unilimit0909.github.io/virtualenergy-energy/versions/v5-energy-city/
- v5 (English): https://unilimit0909.github.io/virtualenergy-energy/versions/v5-energy-city/en/
- 에너지플라자: https://energyplaza.co.kr
- 준비 중 안내(Virtual Labs 연구소): https://unilimit0909.github.io/virtualenergy-energy/versions/coming-soon/?s=labs

## 운영 파일과의 관계

- `/index.html`: 기존 원본 파일, 변경하지 않음.
- `/preview/index.html`: 기존 v2 미리보기 파일, 변경하지 않음.
- `/versions/v1-original/index.html`: v1 별도 복제본.
- `/versions/v2-mrc-ems/index.html`: v2 별도 복제본.
- `/versions/v3-ems-first/index.html`: 사용자가 업로드한 V3 원본을 별도 보관 (기존 파일 미변경).
- `/versions/v4-device-to-grid/index.html`: v3를 바탕으로 문구와 디자인을 다듬은 v4 (v3 파일은 변경하지 않음).
- `/versions/v5-energy-city/index.html`: 버추얼 에너지 시티(Virtual City의 에너지 지구). 폴더 이름은 링크 유지를 위해 그대로 둠.
- `/versions/v4-device-to-grid/en/index.html`: v4 영문판. 헤더의 KO | EN으로 전환. 한글판 문구를 바꾸면 `en/translations_ko_en.py`의 번역표도 함께 고쳐야 함.
- `/versions/v5-energy-city/en/index.html`: v5 영문판. 영문 홈페이지(v4/en)에 내장됨. 번역표는 `en/translations_ko_en.py` (v4 번역표 위에 덧붙여 사용).
- `/versions/coming-soon/index.html`: Virtual Labs 연구소 링크가 향하는 준비 중 안내 페이지 (`?s=labs|ct|data|chain|ai`). 에너지플라자 링크는 모두 https://energyplaza.co.kr 로 연결됩니다.

**주의:** 이 문서는 저장소 내부의 버전 분리를 설명합니다. 실제 https://virtualenergy.kr/energy/ 배포에는 별도 작업이 필요합니다. GitHub Pages 공개 여부 및 주소의 정상 작동은 설정에 따릅니다.

## 정식 사이트 (virtualenergy.co.kr)

`tools/build_site.py`가 위 시안 중 현재 버전을 정식 주소 구조로 조립해 `dist/`에 만듭니다.
Cloudflare Pages 설정: 빌드 명령 `python3 tools/build_site.py`, 출력 디렉터리 `dist`.

| 주소 | 원본 |
| --- | --- |
| `/` | `versions/v4-device-to-grid/index.html` |
| `/en/` | `versions/v4-device-to-grid/en/index.html` |
| `/city/` | `versions/v5-energy-city/index.html` |
| `/city/en/` | `versions/v5-energy-city/en/index.html` |
| `/coming-soon/` | `versions/coming-soon/index.html` |
