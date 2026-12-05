import os
from typing import TypedDict, List, Dict
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END

load_dotenv()

# Gemini 모델 초기화 (최신 무료 티어 모델)
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY"),
)

# 리스트 형태의 응답에서도 텍스트만 안전하게 추출하는 함수
def extract_text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        texts = []
        for item in content:
            if isinstance(item, str):
                texts.append(item)
            elif isinstance(item, dict) and "text" in item:
                texts.append(item["text"])
        return "".join(texts)
    return str(content)

# 1. 에이전트 간 공유할 상태(State) 정의
class NewsletterState(TypedDict):
    raw_news: List[Dict]
    curated_summary: str
    html_content: str

# 2. 노드 1: 중복 제거 및 핵심 기사 선별·요약 (Curator)
def curator_node(state: NewsletterState):
    news_text = "\n".join(
        [f"- {item['title']} (링크: {item['link']})" for item in state["raw_news"]]
    )
    prompt = f"""
    당신은 KBO 프로야구 전문 에디터입니다.
    아래 최근 24시간 동안 수집된 KBO 뉴스 목록에서 중복되는 이슈를 하나로 묶고,
    야구 팬이 꼭 알아야 할 핵심 뉴스 5개만 선별해 주세요.

    각 뉴스마다 아래 형식으로 정리하세요:
    - 헤드라인 (흥미롭게)
    - 핵심 요약 (2~3줄)
    - 원문 링크 (반드시 아래 목록의 링크를 그대로 유지)

    [수집된 뉴스 목록]
    {news_text}
    """
    response = llm.invoke(prompt)
    return {"curated_summary": extract_text(response.content)}

# 3. 노드 2: 모바일 친화적 HTML 뉴스레터 편집 (Composer)
def composer_node(state: NewsletterState):
    prompt = f"""
    당신은 뉴스레터 디자이너입니다.
    아래 KBO 뉴스 요약본을 모바일 이메일 앱에서 읽기 편하고 깔끔한 HTML 뉴스레터로 변환해 주세요.

    조건:
    - 인라인 CSS를 사용해 카드 형태로 깔끔하게 스타일링
    - 상단에 '⚾ 오늘의 KBO 데일리 브리핑' 헤더 추가
    - 각 기사 하단에 '기사 원문 보기' 버튼 또는 링크 포함
    - 코드 블록(```html 등) 없이 순수 HTML 코드만 출력

    [뉴스 요약본]
    {state["curated_summary"]}
    """
    response = llm.invoke(prompt)
    raw_html = extract_text(response.content)
    # 혹시 마크다운 코드블록이 섞여 나오면 제거
    clean_html = raw_html.replace("```html", "").replace("```", "").strip()
    return {"html_content": clean_html}

# 4. 그래프 조립
workflow = StateGraph(NewsletterState)
workflow.add_node("curator", curator_node)
workflow.add_node("composer", composer_node)

workflow.set_entry_point("curator")
workflow.add_edge("curator", "composer")
workflow.add_edge("composer", END)

newsletter_app = workflow.compile()