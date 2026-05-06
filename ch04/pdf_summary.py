import pymupdf
import os
from openai import OpenAI
from dotenv import load_dotenv

# 환경 변수 로드
load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

# [기능 1] PDF에서 텍스트 추출 (전처리 포함)
def pdf_to_text(pdf_file_path: str):
    doc = pymupdf.open(pdf_file_path)
    
    header_height = 80
    footer_height = 80
    full_text = ''

    for page in doc:
        rect = page.rect
        # 헤더와 푸터를 제외한 본문 영역만 추출
        text = page.get_text(clip=(0, header_height, rect.width, rect.height - footer_height))
        full_text += text + '\n' + '-'*30 + '\n'

    # 파일명만 추출해서 .txt 경로 생성
    pdf_file_name = os.path.basename(pdf_file_path)
    pdf_file_name = os.path.splitext(pdf_file_name)[0]
    
    output_dir = "ch04/output"
    os.makedirs(output_dir, exist_ok=True)
    
    txt_file_path = f"{output_dir}/{pdf_file_name}_with_preprocessing.txt"
    
    with open(txt_file_path, 'w', encoding='utf-8') as f:
        f.write(full_text)
        
    return txt_file_path

# [기능 2] 텍스트 파일을 읽어 AI 요약 생성
def summarize_txt(file_path: str):
    client = OpenAI(api_key=api_key)

    with open(file_path, 'r', encoding='utf-8') as f:
        txt = f.read()

    system_prompt = f'''
    너는 다음 글을 요약하는 봇이다. 아래 글을 읽고, 저자의 문제 인식과 주장을 파악하여 주요 내용을 요약하라.
    작성 포맷:
    # 제목
    ## 저자의 문제 인식 및 주장 (15문장 이내)
    ## 저자 소개
    
    텍스트:
    {txt}
    '''

    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.1,
        messages=[{"role": "system", "content": system_prompt}]
    )
    return response.choices[0].message.content

# [최종] 추출과 요약을 한 번에 실행하는 함수
def summarize_pdf(pdf_file_path: str, output_file_path: str):
    print("1. PDF에서 텍스트를 추출하는 중...")
    txt_file_path = pdf_to_text(pdf_file_path)
    
    print("2. AI가 내용을 요약하는 중...")
    summary = summarize_txt(txt_file_path)
    
    with open(output_file_path, 'w', encoding='utf-8') as f:
        f.write(summary)
    
    return summary

# --- 메인 실행부 ---
if __name__ == "__main__":
    # 파일 경로 설정 (본인의 PDF 파일명으로 수정하세요)
    input_pdf = "ch04/data/test.pdf" 
    output_txt = "ch04/output/crop_model_summary2.txt"

    if os.path.exists(input_pdf):
        final_summary = summarize_pdf(input_pdf, output_txt)
        print("\n" + "="*30 + " 요약 결과 " + "="*30)
        print(final_summary)
        print(f"\n✅ 요약본이 저장되었습니다: {output_txt}")
    else:
        print(f"❌ 파일을 찾을 수 없습니다: {input_pdf}")