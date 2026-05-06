import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

def create_db():
    try:
        # 1. 파일 있는지 확인
        file_name = "city_plan.pdf"
        if not os.path.exists(file_name):
            print(f"❌ 에러: {file_name} 파일이 폴더에 없습니다! 파일명을 확인하세요.")
            return

        print("1. PDF 로드 시작...")
        loader = PyPDFLoader(file_name)
        docs = loader.load()
        print(f"✅ 로드 완료! (페이지 수: {len(docs)})")

        print("2. 문서 쪼개기 시작...")
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        splits = text_splitter.split_documents(docs)
        print(f"✅ 쪼개기 완료! (조각 수: {len(splits)})")

        print("3. DB 생성 및 저장 시작 (임베딩 중)...")
        # 저장 경로 설정
        persist_directory = "./chroma_store"
        
        vectorstore = Chroma.from_documents(
            documents=splits,
            embedding=OpenAIEmbeddings(model='text-embedding-3-large'),
            persist_directory=persist_directory
        )
        print(f"🚀 성공! '{persist_directory}' 폴더가 생성되었습니다.")

    except Exception as e:
        print(f"❌ 예상치 못한 에러 발생: {e}")

if __name__ == "__main__":
    create_db()