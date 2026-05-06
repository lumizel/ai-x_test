from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

def summarize_txt(file_path: str):
    client = OpenAI(api_key=api_key)

    # 1. 텍스트 파일 읽기
    with open(file_path, 'r', encoding='utf-8') as f:
        txt = f.read()

    # 2. 프롬프트 설정 (요약 가이드라인)
    system_prompt = f'''
    너는 다음 글을 요약하는 봇이다. 아래 글을 읽고, 저자의 문제 인식과 주장을 파악하고, 주요 내용을 요약하라.

    작성해야 하는 포맷은 다음과 같다.

    # 제목
    ## 저자의 문제 인식 및 주장 (15문장 이내)
    ## 저자 소개

    ==================== 이하 텍스트 ====================
    {txt}
    '''

    # 3. OpenAI API 호출
    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.1, # 요약이므로 일관성을 위해 낮은 값 설정
        messages=[
            {"role": "system", "content": system_prompt},
        ]
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    # 아까 저장했던 전처리된 텍스트 파일 경로
    file_path = "ch04/output/test_with_preprocessing.txt"
    
    if not os.path.exists(file_path):
        print(f"❌ 요약할 파일을 찾을 수 없습니다: {file_path}")
    else:
        print("⏳ AI가 논문을 요약 중입니다. 잠시만 기다려 주세요...")
        summary = summarize_txt(file_path)
        
        print("\n" + "="*50)
        print(summary)
        print("="*50 + "\n")

        # 4. 요약본을 새로운 파일로 저장
        output_file = "ch04/output/crop_model_summary.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(summary)
            
        print(f"✅ 요약 완료! 결과가 저장되었습니다: {output_file}")