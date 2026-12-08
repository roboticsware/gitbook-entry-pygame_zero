# CLAUDE.md — Antigravity → Claude Code 인수인계 문서

- **작성일**: 2026-12-09
- **대상 레포지토리**: `/Users/comseong/n_lm/books/gitbook-entry-pygame_zero` (`origin`: `https://github.com/roboticsware/gitbook-entry-pygame_zero`)
- **총 Antigravity 대화 수 / 스텝 수**: 1건 / 451스텝 (`897a198e-fd8a-4501-bef1-603fc1a07c44`, *Pygame Zero Repository Code Sync*)
- **최근 작업일**: 대화 기준 2026-12-06 / 레포지토리 마지막 커밋 2026-12-03 (`26bf5fa`)

---

## 1. 프로젝트 개요

- **목적**: 엔트리(Entry) 기초 교재의 7개 예제를 **Pygame Zero(Python)**로 구현하며 파이썬을 학습하는 **우즈베크어판 GitBook 전자책**(`"Pygame Zero" yordamida Python o'rganish`) 저장소이자, 해당 마크다운 원고를 단일 출판 품질 PDF로 빌드하기 위한 Python PDF 컨버터(`convert_gitbook_to_pdf.py`)를 포함하는 프로젝트입니다.
- **저자 / 번역자**:
  - 저자: JJ (`comseong@gmail.com`)
  - 우즈베크어 번역: Komron (`knmv2311@gmail.com`)
- **기술 스택**:
  - **문서**: GitBook Markdown (`SUMMARY.md`, `{% hint %}`, `{% code %}`, `{% embed %}`, `<figure>`, Mermaid 등)
  - **PDF 빌드 파이프라인**: Python 3.9+, `weasyprint>=60.0`, `markdown>=3.5`, `pygments>=2.15`, `beautifulsoup4>=4.12.0`, `pypdf>=5.0`, `Pillow>=10.0` (`requirements.txt` 기준)
  - **CI 워크플로우**: `.github/workflows/convert-to-pdf.yml` (`baileyjm02/markdown-to-pdf@v1` 기반 레거시 워크플로우 존재)
- **연관 레포지토리 / 워크스페이스**:
  - `/Users/comseong/n_lm/books/pygame_zero-entry_basic`: 한국어 원본 GitBook 저장소. 상위 폴더의 `/Users/comseong/n_lm/books/pygame_zero-entry_basic.code-workspace`로 두 레포가 함께 묶여 관리됨.
  - `/Users/comseong/n_lm/books/gitbook-python-esp`: 동일한 Antigravity 대화 후반부에서 PDF 컨버터를 공유·개선하며 함께 작업한 형제 도서 레포.

---

## 2. 디렉토리 구조 및 핵심 파일

```text
gitbook-entry-pygame_zero/
├── README.md                        # 도서 표지/소개 메타데이터 및 커버 이미지 링크
├── SUMMARY.md                       # GitBook 전체 목차 트리 (PDF 빌드 순서 기준)
├── kirish.md                        # 서문 (Kirish)
├── pygame-zero_kutubxonasi.md       # 1장. Pygame Zero 라이브러리
├── dev_muhit.md                     # 2장. 개발 환경 준비
├── hello_world.md                   # 3장. Hello World 시작하기
├── oyin-sikli.md                    # 4장. 게임 루프 이해하기
├── kodlash_boshlash/                # 5장. 엔트리 기초 7개 예제 코딩 본문 (11개 .md 파일)
│   ├── README.md
│   ├── kuchuk-mushuk_1.md ~ _4.md   # 5.1.1~5.1.4 개와 고양이 인사 (순차)
│   ├── gul_yasash.md                # 5.2 꽃잎 하나로 꽃 만들기 (반복)
│   ├── changyutgich.md              # 5.3 로봇 청소기 장애물 (조건)
│   ├── rasm_chizish.md              # 5.4 그림판 만들기 (이벤트)
│   ├── sakrashni_sanash.md          # 5.5 팔 벌려 뛰기 횟수 세기 (변수)
│   ├── xazinani_ochish.md           # 5.6 보물상자 비밀번호 (입출력)
│   └── korsichqon_oyini.md          # 5.7 두더지 잡기 게임 (종합)
├── ilova/                           # 부록 (4개 .md 파일)
│   ├── README.md
│   ├── ilgori_kuchuk_mushuk.md      # 개와 고양이 대화 심화 코딩
│   ├── exe_fayliga.md               # EXE 파일로 패키징하기
│   └── mu_tezkor_tugmalar.md        # Mu 에디터 단축키
├── .gitbook/assets/                 # 도서 내 이미지 및 A4 앞표지 PNG 에셋
├── .github/workflows/
│   └── convert-to-pdf.yml           # main 푸시 시 동작하는 GitHub Actions PDF 워크플로우
├── convert_gitbook_to_pdf.py        # GitBook → 단일 출판용 PDF 원클릭 변환 스크립트 (1,497줄)
├── CONVERTER_MANUAL.md              # convert_gitbook_to_pdf.py 공식 사용 설명서 (한국어)
├── requirements.txt                 # PDF 컨버터 Python 의존성 목록
├── .gitignore                       # __pycache__, .DS_Store, pub/mermaid_cache/ 등 제외
└── pub/pdf/
    └── PygameZero-Entry_basic_v1.1.0.pdf  # 빌드·커밋된 PDF 산출물
```

---

## 3. Antigravity 주요 작업 이력

대화 `897a198e-fd8a-4501-bef1-603fc1a07c44`(*Pygame Zero Repository Code Sync*, 총 451스텝)에서 본 레포 및 연관 레포에 대해 다음 작업이 순차적으로 진행되었습니다.

1. **원본 레포(`pygame_zero-entry_basic`) → 우즈벡어판(`gitbook-entry-pygame_zero`) 동기화 (커밋 `03a736b`, 2026-11-11)**
   - 한국어 원본(`pygame_zero-entry_basic`)의 커밋 `8175a409b8f3863da0d87c585d4873cbb8aab75c` 이후 최신 커밋까지의 코드 및 본문 수정사항을 검토하여 본 레포에 반영 (`Apply new changes to this book for v1.3`).
   - 반영 원칙 적용: 파이썬 예제 코드 내부의 한국어 주석은 제거하고, 본문 설명 수정사항은 우즈베크어로 번역해 `SUMMARY.md`, `kirish.md`, `kodlash_boshlash/*.md`, `ilova/ilgori_kuchuk_mushuk.md` 등 12개 파일에 적용.
   - 직전/동시기에 GitBook 웹 에디터 연동 커밋 `ba724da` (`GITBOOK-152`, 2026-11-10)도 `main`에 머지됨.

2. **GitBook → PDF 원클릭 컨버터 및 매뉴얼 구축 (커밋 `3466923`, 2026-11-11)**
   - `convert_gitbook_to_pdf.py`, `CONVERTER_MANUAL.md`, `requirements.txt`, `.gitignore` 신규 작성 및 `pub/pdf/PygameZero-Entry_basic_v1.1.0.pdf` 생성.
   - 표/컬럼 레이아웃 붕괴(`data-hidden` 처리 포함), 우측 경계 넘침, 상단 러닝 헤더 글자 깨짐 등 초기 렌더링 이슈를 수정.
   - A4 풀블리드 앞표지, 도트 리더(`target-counter`/`leader('.')`) 목차, PDF 북마크(Outlines), GitBook `{% hint %}` / GFM 콜아웃 + 인라인 SVG 아이콘, Pygments 코드 하이라이팅, Mermaid 다이어그램(`mermaid.ink` + `pub/mermaid_cache/` 캐싱), 요약 뒷표지 지원 구현.

3. **컨버터 뒷표지 이미지 옵션 추가 및 `.gitignore` 정리 (커밋 `26bf5fa`, 2026-12-03)**
   - `convert_gitbook_to_pdf.py`에 `--back-cover-image` CLI 옵션을 추가하여, 이미지 경로가 지정된 경우(`.text-cover`가 아닐 때) A4 전체 크기(`210mm x 297mm`) 뒤표지 이미지를 삽입하고 미지정/미존재 시 기존 HTML/CSS 뒤표지를 렌더링하도록 구현.
   - `.gitignore`에 `pub/mermaid_cache/` 추가.

4. **(참고) 동일 대화 후반부 형제 레포(`gitbook-python-esp`) 작업 내역 (2026-12-03 ~ 12-06)**
   - 대화 말미에는 본 레포의 `convert_gitbook_to_pdf.py`를 참고해 작업하던 `gitbook-python-esp/convert_gitbook_to_pdf.py` 쪽에 `--back-cover-image` 추가 및 `<mark style="color:...">` / `$primary` 등 CSS 변수 치환 / `mark code { color: inherit !important; }` 수정이 진행되었습니다.
   - 해당 `<mark>` 관련 후속 패치는 현재 `gitbook-python-esp`에만 적용된 상태이며, 본 레포(`gitbook-entry-pygame_zero`)의 `convert_gitbook_to_pdf.py`는 커밋 `26bf5fa` 상태 그대로입니다.

---

## 4. 현재 상태 및 이어서 할 작업

- **현재 Git 상태**:
  - 브랜치: `main` (`origin/main`과 동기화됨)
  - 워킹 트리: **clean** (uncommitted / untracked 변경사항 없음)
  - 최신 커밋: `26bf5fa` (`Add backcover option to PDF coverter`, 2026-12-03)
- **미완료 항목 / 확인 및 후속 작업 후보**:
  1. **뒤표지 이미지 파일 연결 및 최신 PDF 재빌드**:
     - 커밋 `26bf5fa`에서 `--back-cover-image` 옵션이 추가되었으나, 기본값은 `None`이며 저장소 내 별도 뒤표지 이미지 파일이나 `PygameZero-Entry_basic_v1.1.0.pdf` 이후 버전(`v1.3` 등) PDF 재빌드 커밋은 아직 반영되지 않았습니다. 뒤표지 이미지 준비 시 `--back-cover-image`를 지정해 최신 PDF를 재생성하세요.
  2. **컨버터 개선사항 역이식 여부 검토**:
     - 형제 레포(`gitbook-python-esp/convert_gitbook_to_pdf.py`)에 적용된 `<mark style="color:blue;">`·GitBook 테마 변수(`$primary` 등) 치환 및 `mark code { color: inherit !important; }` 수정이 본 도서의 마크다운에도 필요한지 점검 후 필요 시 반영하세요(현재 본 레포는 `mark`에 `yellow/orange/purple/green` 규칙만 정의되어 있음).
  3. **`CONVERTER_MANUAL.md` 옵션 문서 동기화**:
     - `convert_gitbook_to_pdf.py`에 추가된 `--back-cover-image` 옵션이 `CONVERTER_MANUAL.md` 4절 CLI 옵션 표에는 아직 반영되어 있지 않습니다. 문서 업데이트 시 함께 추가하세요.
  4. **레거시 GitHub Actions 워크플로우 점검**:
     - `.github/workflows/convert-to-pdf.yml`은 여전히 `baileyjm02/markdown-to-pdf@v1`을 사용해 `pdfs/`에 커밋하는 구형 설정으로 남아 있습니다.

---

## 5. 개발·빌드·테스트 명령어 및 작업 컨벤션

### PDF 빌드 및 검수 명령어 (`CONVERTER_MANUAL.md` 및 `convert_gitbook_to_pdf.py` 기준)

```bash
# 1) 의존성 설치 (Python 3.9+ 권장)
pip install -r requirements.txt

# 2) 기본 원클릭 PDF 빌드 (출력: pub/pdf/Pygame_Zero_yordamida_Python_organish.pdf)
python3 convert_gitbook_to_pdf.py

# 3) 뒤표지 이미지 지정 및 출력 파일명 커스터마이징 예시
python3 convert_gitbook_to_pdf.py \
  --back-cover-image ".gitbook/assets/<back_cover_file>.png" \
  --output "pub/pdf/PygameZero-Entry_basic_v1.3.0.pdf"

# 4) 중간 HTML만 생성해 브라우저에서 빠르게 레이아웃 검수
python3 convert_gitbook_to_pdf.py --html-only

# 5) PDF 생성 시 중간 HTML 파일도 함께 보존
python3 convert_gitbook_to_pdf.py --keep-html

# 6) CLI 전체 옵션 확인
python3 convert_gitbook_to_pdf.py --help
```

### 작업 컨벤션 및 주의사항

- **원본-번역본 동기화 규칙**:
  - 한국어 원본(`pygame_zero-entry_basic`)의 변경사항을 이 레포에 반영할 때는 **코드 블록 안의 한국어 주석은 제거**하고, **본문·표·콜아웃 설명은 우즈베크어로 번역**하여 반영합니다.
- **빌드 캐시 및 산출물**:
  - Mermaid 다이어그램 렌더링 시 `https://mermaid.ink`를 호출하며 캐시는 `pub/mermaid_cache/`에 저장됩니다(`.gitignore`에 등록됨).
  - 별도 자동 테스트 스위트는 없으며, 변경 후 `python3 convert_gitbook_to_pdf.py --html-only` 또는 전체 PDF 빌드로 페이지 수·레이아웃·에셋 경로 누락 여부를 직접 검증합니다.
- **도서 메타데이터 기본값**:
  - `convert_gitbook_to_pdf.py`의 `main()` 기본값: `--summary SUMMARY.md`, `--output pub/pdf/Pygame_Zero_yordamida_Python_organish.pdf`, `--cover-image ".gitbook/assets/By 7 Entry examples, Learn Python_Cover (1080 x 1350px-A4).png"`, `--back-cover-image None`.
