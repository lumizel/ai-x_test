import os
import pytz
from datetime import datetime
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool

load_dotenv()

# 1. 도구 정의 (image_b1f24e.png 참고)
@tool
def get_current_time(timezone: str, location: str) -> str:
    """현재 시각을 반환하는 함수"""
    tz = pytz.timezone(timezone)
    now = datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
    return f"{location} 현재 시각: {now}"

# 2. 모델 설정 및 도구 바인딩 (image_d2a33f.png 참고)
llm = ChatOpenAI(model="gpt-4o-mini")
tools = [get_current_time]
# 사진에 나온 llm_with_tools.bind_tools(tools) 부분입니다.
llm_with_tools = llm.bind_tools(tools)

# 3. 메시지 설정
messages = [
    SystemMessage(content="너는 사용자의 질문에 답변을 하기 위해 tools를 사용할 수 있다."),
    HumanMessage(content="내 이름은 홍길동이야. 지금 서울은 몇 시야?")
]

# 4. 첫 번째 호출: AI가 도구 사용을 결정함
response = llm_with_tools.invoke(messages)
messages.append(response)

# 5. 핵심: AI가 도구를 쓰겠다고 하면(tool_calls가 있으면) 직접 실행해줘야 함!
if response.tool_calls:
    for tool_call in response.tool_calls:
        # 도구 실행 (get_current_time 함수 호출)
        # AI가 보낸 파라미터(timezone='Asia/Seoul' 등)를 그대로 넣습니다.
        output = get_current_time.invoke(tool_call["args"])
        
        # 도구 실행 결과를 ToolMessage에 담아 추가 (이게 빠지면 AI가 모름)
        messages.append(ToolMessage(tool_call_id=tool_call["id"], content=str(output)))

    # 도구 결과까지 포함해서 다시 물어봄
    final_response = llm_with_tools.invoke(messages)
    print(f"최종 응답: {final_response.content}")
else:
    print(f"응답: {response.content}")