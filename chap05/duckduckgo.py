import os
from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

load_dotenv()

# 1. 도구 및 모델 설정
search = DuckDuckGoSearchRun()
tools = [search]
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# 2. 에이전트 생성 (langgraph 방식 - AgentExecutor 불필요)
agent_executor = create_react_agent(llm, tools)

# 3. 질문 던지기
try:
    print("🚀 검색 시작...")
    response = agent_executor.invoke({"messages": [("user", "BTS 신곡 반응 어때?")]})
    print(f"\n✅ 답변: {response['messages'][-1].content}")
except Exception as e:
    print(f"\n❌ 실행 중 에러 발생: {e}")