import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage

# 1. 앞서 만든 리트리버 파일 불러오기
import retriever

# 모델 초기화
llm = ChatOpenAI(model="gpt-4o-mini")

# 사용자의 메시지를 스트리밍 방식으로 처리하는 함수
def get_ai_response(messages):
    response = llm.stream(messages)
    for chunk in response:
        yield chunk.content # 스트림릿에서 한 글자씩 출력하기 위해 content 전달

# Streamlit 앱 제목
st.title("┌ GPT-4o Langchain Chat ┘")

# 세션 상태에 메시지 저장 공간 초기화
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        SystemMessage(content="너는 문서에 기반해 답변하는 도시 정책 전문가야.")
    ]

# 화면에 기존 대화 내역 출력
for msg in st.session_state.messages:
    if msg.content:
        if isinstance(msg, SystemMessage):
            st.chat_message("system").write(msg.content)
        elif isinstance(msg, AIMessage):
            st.chat_message("assistant").write(msg.content)
        elif isinstance(msg, HumanMessage):
            st.chat_message("user").write(msg.content)

# 사용자 입력 처리
if prompt := st.chat_input():
    st.chat_message("user").write(prompt)
    st.session_state.messages.append(HumanMessage(content=prompt))
    
    print(f"user\t: {prompt}")

    # 2. 질문 보강 (Query Augmentation) 실행
    augmented_query = retriever.query_augmentation_chain.invoke({
        "messages": st.session_state["messages"],
        "query": prompt,
    })
    print(f"augmented_query\t: {augmented_query}")

    # 3. 문서 검색 및 답변 생성
    with st.spinner(f"AI가 답변을 준비 중입니다... '{augmented_query}'"):
        # AI 응답을 스트리밍으로 출력
        response_container = st.chat_message("assistant")
        # 실제 답변 생성 시 리트리버를 통해 검색된 문맥을 넣어야 하므로 수정이 필요할 수 있으나 
        # 사진의 로직대로 흐름을 구성합니다.
        result = response_container.write_stream(get_ai_response(st.session_state["messages"]))
    
    st.session_state["messages"].append(AIMessage(content=result))