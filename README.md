# ⚾ KBO Daily Newsletter Automation

매일 아침 최신 KBO 프로야구 뉴스를 자동으로 수집하고, AI로 핵심만 요약해 이메일로 발송하는 서버리스(Serverless) 뉴스레터 자동화 파이프라인입니다.

## ✨ 주요 기능
- **뉴스 자동 수집 (`collector.py`)**: 매일 최신 KBO 관련 뉴스 데이터를 자동으로 크롤링/수집합니다.
- **AI 요약 및 큐레이션 (`agents.py`)**: Google Gemini API와 LangChain/LangGraph를 활용해 수집된 기사의 핵심 내용을 읽기 좋은 뉴스레터 형식으로 요약합니다.
- **이메일 자동 발송 (`mailer.py`)**: 요약된 뉴스레터를 Gmail SMTP를 통해 지정된 수신자 메일함으로 발송합니다.
- **무중단 클라우드 자동화 (GitHub Actions)**: 별도의 서버나 PC를 켜두지 않고도 매일 정해진 시간에 워크플로우가 자동 실행됩니다.

## 🛠 기술 스택
- **Language**: Python 3.12
- **AI / LLM**: Google Gemini API (`gemini-3.5-flash-lite`), LangChain, LangGraph
- **Automation**: GitHub Actions (Schedule / Workflow Dispatch)
- **Notification**: Gmail SMTP

## 📂 프로젝트 구조
```text
kbo-newsletter/
├── .github/
│   └── workflows/
│       └── daily_newsletter.yml  # GitHub Actions 자동 실행 워크플로우
├── agents.py                     # AI 뉴스 요약 및 에이전트 로직
├── collector.py                  # KBO 뉴스 데이터 수집 모듈
├── mailer.py                     # Gmail SMTP 메일 발송 모듈
├── main.py                       # 전체 파이프라인 실행 진입점
└── requirements.txt              # 의존성 패키지 목록
```

## ⚙️ 환경 변수 설정 (Secrets)
로컬 실행 시 `.env` 파일에, 클라우드 자동화 시 GitHub 저장소의 `Settings > Secrets and variables > Actions`에 아래 4개의 환경 변수를 등록해야 합니다.

| 변수명 | 설명 |
| :--- | :--- |
| `GEMINI_API_KEY` | Google AI Studio에서 발급받은 Gemini API 키 |
| `GMAIL_USER` | 발신용 Gmail 계정 주소 |
| `GMAIL_APP_PASSWORD` | 발신 계정의 Google 앱 비밀번호 (16자리) |
| `RECEIVER_EMAIL` | 뉴스레터를 수신할 이메일 주소 |

## 🚀 로컬 실행 방법
```bash
# 1. 저장소 클론
git clone [https://github.com/kdhksk1-pixel/kbo-newsletter.git](https://github.com/kdhksk1-pixel/kbo-newsletter.git)
cd kbo-newsletter

# 2. 가상환경 생성 및 패키지 설치
python -m venv venv
pip install -r requirements.txt

# 3. 파이프라인 실행
python main.py
```

## 📝 트러블슈팅 및 개선 기록
- **보안 관리**: `.gitignore`를 통해 `.env`와 `venv`를 버전 관리에서 제외하고, GitHub Secrets를 활용해 API 키와 계정 정보를 안전하게 주입하도록 구성했습니다.
- **스케줄링 지연 대응**: GitHub Actions 무료 플랜의 정각(`0 23 * * *`) 트래픽 집중으로 인한 실행 지연 및 누락을 완화하기 위해 실행 시간 분산 및 수동 트리거(`workflow_dispatch`)를 함께 적용했습니다.
