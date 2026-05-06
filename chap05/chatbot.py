from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv
from typing import Annotated
from typing_extensions import TypedDict

load_dotenv()

# 1. 상태 정의
class State(TypedDict):
    messages: Annotated[list, add_messages]

# 2. 툴 설정
search = DuckDuckGoSearchRun()
tools = [search]

# 3. 모델에 툴 바인딩
llm = ChatOpenAI(model="gpt-4o-mini")
llm_with_tools = llm.bind_tools(tools)

# 4. 챗봇 노드 (시스템 메시지 추가)
def chatbot(state: State):
    system = SystemMessage(content=(
        "당신은 유능한 AI 어시스턴트입니다. "
        "날씨나 최신 정보가 필요하면 반드시 검색 도구를 사용하세요. "
        "검색 결과가 있으면 그 내용을 바탕으로 구체적으로 답변하세요. "
        "모른다고 하지 말고 검색해서 알려주세요."
    ))
    messages = [system] + state["messages"]
    return {"messages": [llm_with_tools.invoke(messages)]}

# 5. 메모리 + 그래프 구성
memory = MemorySaver()
graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools", ToolNode(tools=tools))

graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", tools_condition)
graph_builder.add_edge("tools", "chatbot")

graph = graph_builder.compile(checkpointer=memory)

# 6. 스레드 설정
config = {"configurable": {"thread_id": "user-001"}}

# 7. 대화 루프
print("🤖 LangGraph 챗봇 (대화 기억 + 검색 가능!)")
print("종료하려면 'exit' 입력")
print("-" * 40)

while True:
    user_input = input("나: ")
    
    if user_input.lower() in ["exit", "quit", "종료"]:
        print("챗봇 종료!")
        break
    
    result = graph.invoke(
        {"messages": [HumanMessage(content=user_input)]},
        config=config
    )
    ai_message = result["messages"][-1]
    print(f"AI: {ai_message.content}")
    print()