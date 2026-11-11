# GitBook to PDF 원클릭 전자책 출판 컨버터 사용 설명서

본 문서는 `gitbook-entry-pygame_zero` 깃북(GitBook) 마크다운 프로젝트를 **한 번의 명령어 실행으로 출판물 품질의 단일 완성형 PDF 전자책으로 변환**해 주는 전용 컨버터(`convert_gitbook_to_pdf.py`)의 공식 사용 매뉴얼입니다.

---

## 1. 개요 (Overview)

GitBook 전용 문법(`{% hint %}`, `{% code %}`, `{% embed %}`, `<figure>`, `:1234:`, `🔢` 등)과 로컬 에셋 경로(`.gitbook/assets/...`)를 완전 자동 파싱하여, `SUMMARY.md` 목차 트리에 맞춰 앞표지(A4 고해상도 표지), 도트 리더(Dot-leader) 목차, 챕터 본문, 그리고 도서 요약이 담긴 뒷표지까지 완벽하게 정돈된 고품질 **PDF** 파일을 1-Shot으로 생성합니다.

* **도서명**: "Pygame Zero" yordamida Python o'rganish (Pygame Zero를 활용한 파이썬 학습)
* **부제**: Entry boshlang'ich kitobidagi 7 ta misoldan foydalanib Pythonni o'rganamiz (엔트리 기초책 7개 예제를 클론하며 파이썬 배우기)
* **저자**: JJ (`comseong@gmail.com`)
* **우즈베크어 번역**: Komron (`knmv2311@gmail.com`)
* **기본 출력 파일**: `pub/pdf/Pygame_Zero_yordamida_Python_organish.pdf`

---

## 2. 사전 요구사항 및 설치 (Installation)

### 1) 파이썬 환경
* Python 3.9 이상 권장

### 2) 필수 패키지 설치
프로젝트 루트 디렉터리에서 아래 명령어를 실행하여 필요한 패키지를 설치합니다:
```bash
pip install -r requirements.txt
```

#### `requirements.txt` 패키지 구성:
* `weasyprint>=60.0`: W3C Paged Media 기반 출판 품질 PDF 렌더링 엔진
* `markdown>=3.5`: Python-Markdown 파서 및 확장 모듈 (tables, fenced_code, md_in_html)
* `pygments>=2.15`: 코드 블록 구문 강조(Syntax Highlighting) 엔진
* `pypdf>=5.0`: PDF 검증 및 총 페이지/메타데이터 분석
* `Pillow>=10.0`: 이미지 분석 및 해상도 최적화
* `beautifulsoup4>=4.12.0`: HTML 및 DOM 파싱

---

## 3. 변환 실행 방법 (Quick Start)

### 1) 기본 원클릭 빌드
터미널에서 아래 명령어를 실행하면 즉시 출판용 PDF가 생성됩니다:
```bash
python3 convert_gitbook_to_pdf.py
```
* **기본 출력 경로**: `pub/pdf/Pygame_Zero_yordamida_Python_organish.pdf`
* **소요 시간**: 약 10~20초

### 2) 중간 HTML 파일 확인 및 보존
WeasyPrint로 렌더링하기 전 HTML 소스를 브라우저에서 검수하거나 보존하고 싶을 때:
```bash
# 브라우저 검수용 HTML만 즉시 생성 (PDF 렌더링 생략)
python3 convert_gitbook_to_pdf.py --html-only

# PDF 생성과 함께 intermediate HTML 파일 보존
python3 convert_gitbook_to_pdf.py --keep-html
```

---

## 4. CLI 명령어 옵션 안내 (CLI Options)

| 옵션 플래그 | 형태 | 기본값 | 설명 |
| :--- | :--- | :--- | :--- |
| `--summary` | 경로 | `SUMMARY.md` | 목차 구성을 파싱할 `SUMMARY.md` 파일 경로 |
| `--output` | 경로 | `pub/pdf/Pygame_Zero...pdf` | 생성될 PDF 파일의 저장 경로 |
| `--title` | 문자열 | `"Pygame Zero" yordamida...` | 도서 표지 및 러닝 헤더(상단 머리글) 제목 |
| `--subtitle` | 문자열 | `Entry boshlang'ich...` | 도서 표지 부제 |
| `--author` | 문자열 | `JJ (comseong@gmail.com)` | 저자 정보 |
| `--translator` | 문자열 | `Komron (knmv2311@gmail.com)` | 번역자 정보 |
| `--badge` | 문자열 | `ENTRY ASOSIDA PYTHON O‘RGANISH` | 표지 상단 뱃지 텍스트 |
| `--cover-image` | 경로 | `.gitbook/assets/By 7 Entry...png` | 앞표지로 사용할 고해상도 A4 이미지 경로 |
| `--text-cover` | 플래그 | `False` | 이미지 표지 대신 모던 CSS 그라디언트 텍스트 표지 사용 |
| `--include-readme` | 플래그 | `False` | 앞표지 생성 후에도 루트 `README.md`를 본문에 중복 포함할지 여부 |
| `--no-cover` | 플래그 | `False` | 앞표지와 뒷표지를 모두 제외 (내지 및 목차만 출력) |
| `--no-front-cover` | 플래그 | `False` | 앞표지만 제외 |
| `--no-back-cover` | 플래그 | `False` | 뒷표지만 제외 |
| `--html-only` | 플래그 | `False` | PDF 렌더링 없이 중간 HTML만 즉시 생성 |
| `--keep-html` | 플래그 | `False` | PDF 생성 후 중간 HTML 파일 보존 |

---

## 5. 주요 지원 기능 및 레이아웃 특징

1. **A4 풀블리드 고해상도 표지 지원**:
   * 기본 제공되는 A4 규격 표지 이미지(`.gitbook/assets/By 7 Entry examples, Learn Python_Cover (1080 x 1350px-A4).png`)를 여백 없이 깔끔하게 앞표지로 렌더링합니다.
   * `--text-cover` 플래그를 통해 다크 인디고 그라디언트 기반의 텍스트 타이포그래피 표지로 전환할 수도 있습니다.
2. **도트 리더(Dot-leader) 목차 및 PDF 책갈피**:
   * CSS Paged Media의 `target-counter` 및 `leader('.')`를 활용하여 챕터 제목과 실제 페이지 번호 사이를 점선으로 연결하는 정통 출판 스타일 목차를 생성합니다.
   * PDF 뷰어의 좌측 목차(Outlines/Bookmarks) 패널에도 챕터 계층 구조가 그대로 반영됩니다.
3. **GitBook 힌트 박스 및 SVG 벡터 아이콘**:
   * `{% hint style="info|warning|danger|success|tip" %}` 및 GFM(`> [!NOTE]`, `> [!TIP]` 등)을 아름다운 콜아웃 박스로 변환합니다.
   * 외부 폰트 설치 유무와 무관하게 모든 OS에서 깨짐 없이 렌더링되도록 인라인 SVG 벡터 아이콘을 탑재했습니다.
4. **코드 블록 및 구문 강조 (Syntax Highlighting)**:
   * Pygments 엔진과 `JetBrains Mono` 고정폭 폰트를 연동하여 파이썬 코드를 색상 강조하고 줄 번호(Line Numbers)를 깔끔하게 표시합니다.
   * 코드 설명용 이모지(`🔢`, `:1234:`)는 전용 코드 뱃지 SVG 아이콘으로 자동 변환됩니다.
5. **엔트리 vs 파이게임 비교 테이블 및 이미지 크기 최적화**:
   * 테이블 내 나란히 배치되는 좌표계 비교 이미지 등이 셀 너비에 맞게 자연스럽게 스케일링되도록 전용 CSS를 적용했습니다.
   * HTML 태그의 `width="..."`, `height="..."` 속성을 자동 감지하여 인라인 CSS 스타일로 변환하므로 이미지 왜곡이 없습니다.
6. **완성형 뒷표지 (Back Cover)**:
   * 7개 엔트리 프로젝트 소개, 논블로킹(Non-blocking) 게임 루프의 특징, 추천 독자층, 저자/번역자 정보 및 라이선스 고지가 담긴 세련된 뒷표지를 자동으로 생성합니다.
