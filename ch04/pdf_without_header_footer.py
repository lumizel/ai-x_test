import pymupdf
import os

# 1단계: PDF 파일 경로 설정 및 열기 (ch04 폴더 기준)
pdf_file_path = "ch04/data/test.pdf" 
doc = pymupdf.open(pdf_file_path)

# 헤더와 푸터로 간주할 높이 설정 (픽셀 단위)
header_height = 80
footer_height = 80

full_text = ''

# 2단계: 문서 페이지 반복하며 특정 영역의 텍스트만 추출
for page in doc:
    rect = page.rect  # 페이지 전체 크기(좌표) 가져오기
    
    # 본문 영역 지정: (좌상단 x, 좌상단 y, 우하단 x, 우하단 y)
    # y좌표를 헤더 높이만큼 내리고, 푸터 높이만큼 올린 영역만 추출합니다.
    text = page.get_text(clip=(0, header_height, rect.width, rect.height - footer_height))
    
    full_text += text + '\n------------------------------------\n'

# 3단계: 파일명 추출 및 확장자 제거
pdf_file_name = os.path.basename(pdf_file_path)
pdf_file_name = os.path.splitext(pdf_file_name)[0]

# 4단계: 전처리된 내용을 텍스트 파일로 저장
output_dir = "ch04/output"
os.makedirs(output_dir, exist_ok=True) # 폴더가 없으면 자동 생성

txt_file_path = f"{output_dir}/{pdf_file_name}_with_preprocessing.txt"

with open(txt_file_path, 'w', encoding='utf-8') as f:
    f.write(full_text)

print(f"✅ 전처리 완료! 본문만 추출되어 저장되었습니다: {txt_file_path}")