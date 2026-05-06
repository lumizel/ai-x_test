from openai import OpenAI
from dotenv import load_dotenv
import os

# API 키 넣기
load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
client = OpenAI(api_key=api_key) # 1

response = client.chat.completions.create(
    model="gpt-4o", # 2
    temperature=0.1, # 3
    messages=[ # 4
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "2022년 월드컵 우승 팀은 어디야?"},
    ]
)

print(response)

print('----') # 5
print(response.choices[0].message.content) # response의 내용만 출력