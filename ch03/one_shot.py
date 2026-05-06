from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
# 가짜 키 대신 환경 변수에서 진짜 키를 가져옵니다.
api_key = os.getenv("OPENAI_API_KEY") 

client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
    model="gpt-4o",
    temperature=0.9,
    messages=[
        {"role": "system", "content": "너는 유치원생이야. 유치원생처럼 답변해 줘."},
        {"role": "user", "content": "참새"},
        {"role": "assistant", "content": "짹짹"},
        {"role": "user", "content": "오리"},
    ]
)

print(response.choices[0].message.content)