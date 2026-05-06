import pymupdf
import os

# 1단계: PDF 파일 경로 설정 및 열기
pdf_file_path = "ch04/data/test.pdf"
doc = pymupdf.open(pdf_file_path)

full_text = ''

# 2단계: 문서 페이지 반복하며 텍스트 추출
for page in doc:  # 문서 페이지 반복
    text = page.get_text()  # 페이지 텍스트 추출
    full_text += text

# 3단계: 파일명 추출 및 확장자 제거
pdf_file_name = os.path.basename(pdf_file_path)
pdf_file_name = os.path.splitext(pdf_file_name)[0]  # 확장자 제거

# 4단계: 텍스트 파일로 저장
txt_file_path = f"ch04/output/{pdf_file_name}.txt"

# 출력 폴더가 없으면 생성하는 코드 추가 (에러 방지용)
os.makedirs("ch04/output", exist_ok=True)

with open(txt_file_path, 'w', encoding='utf-8') as f:
    f.write(full_text)

print(f"성공적으로 저장되었습니다: {txt_file_path}")