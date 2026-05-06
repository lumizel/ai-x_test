import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

# 1. 임베딩 및 모델 설정
embedding = OpenAIEmbeddings(model='text-embedding-3-large')
llm = ChatOpenAI(model="gpt-4o")

# 2. 로컬에 저장된 Chroma DB 불러오기
persist_directory = "./chroma_store"

vectorstore = Chroma(
    persist_directory=persist_directory,
    embedding_function=embedding
)

# 3. 리트리버 생성 (가장 유사한 문서 3개 추출)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# 4. 문서 결합 체인 생성 (답변 생성용)
question_answering_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "사용자의 질문에 대해 아래 context에 기반하여 답변하라.:\n\n{context}",
        ),
        MessagesPlaceholder(variable_name="messages"),
    ]
)

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

document_chain = (
    {
        "context": lambda x: format_docs(x["context"]),
        "messages": lambda x: x["messages"],
    }
    | question_answering_prompt
    | llm
    | StrOutputParser()
)

# 5. 질문 보강 체인 (Query Augmentation)
query_augmentation_prompt = ChatPromptTemplate.from_messages(
    [
        MessagesPlaceholder(variable_name="messages"),
        (
            "system",
            "기존의 대화 내용을 활용하여 사용자가 질문한 의도를 파악해서 한 문장의 명료한 질문으로 변환하라. "
            "대명사나 이, 저, 그와 같은 표현을 명확한 명사로 표현하라. :\n\n{query}",
        ),
    ]
)

query_augmentation_chain = query_augmentation_prompt | llm | StrOutputParser()