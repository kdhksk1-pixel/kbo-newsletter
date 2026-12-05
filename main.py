from collector import fetch_kbo_news
from agents import newsletter_app
from mailer import send_newsletter

def run():
    print("1. KBO 최신 뉴스 수집 중...")
    raw_news = fetch_kbo_news(limit=15)
    
    if not raw_news:
        print("수집된 뉴스가 없습니다.")
        return

    print(f"2. LangGraph 에이전트 실행 중... (기사 {len(raw_news)}건 분석)")
    result = newsletter_app.invoke({"raw_news": raw_news})

    print("3. 이메일 발송 중...")
    send_newsletter(result["html_content"])

if __name__ == "__main__":
    run()