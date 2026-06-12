import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_path):
    """使用 PyMuPDF 提取所有页面文字，并打印每页状态"""
    full_text = ""
    doc = fitz.open(pdf_path)
    total_pages = len(doc)
    print(f"[DEBUG] PDF总页数: {total_pages}")
    
    for page_num in range(total_pages):
        page = doc[page_num]
        text = page.get_text()
        if text.strip():
            full_text += f"\n--- 第{page_num+1}页 ---\n{text}\n"
            print(f"[DEBUG] 第{page_num+1}页提取到 {len(text)} 个字符")
        else:
            full_text += f"\n--- 第{page_num+1}页（无文字） ---\n"
            print(f"[DEBUG] 第{page_num+1}页无文字")
    
    print(f"[DEBUG] 总共提取字符数: {len(full_text)}")
    return full_text