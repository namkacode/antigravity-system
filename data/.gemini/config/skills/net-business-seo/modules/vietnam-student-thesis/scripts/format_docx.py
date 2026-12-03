import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

def format_document(input_path, output_path=None):
    """
    Tự động chuẩn hóa định dạng một file Word (.docx) bất kỳ về chuẩn báo cáo/luận văn ĐH:
    - Font chữ: Times New Roman
    - Margins: Left 3.0cm, Right 2.0cm, Top 2.0cm, Bottom 2.0cm
    - Căn lề: Justify (căn đều 2 bên) cho nội dung thường
    - Giãn dòng: 1.3 - 1.5 line
    - Thụt đầu dòng: 1.27cm
    """
    if not os.path.exists(input_path):
        print(f"Lỗi: Không tìm thấy file {input_path}")
        return False
        
    if not output_path:
        base, ext = os.path.splitext(input_path)
        output_path = f"{base}_chuan_dinh_dang{ext}"
        
    doc = Document(input_path)
    
    # 1. Chuẩn hóa lề trang cho tất cả các section
    for section in doc.sections:
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.0)
        
    # 2. Chuẩn hóa tất cả các đoạn văn
    for paragraph in doc.paragraphs:
        # Nếu là đoạn trống, bỏ qua
        if not paragraph.text.strip():
            continue
            
        p_text = paragraph.text.strip()
        
        # Kiểm tra nếu là tiêu đề chương
        if p_text.upper().startswith("CHƯƠNG") or p_text.upper().startswith("CHAPTER") or p_text.upper() in ["MỞ ĐẦU", "KẾT LUẬN", "LỜI CAM ĐOAN", "LỜI CẢM ƠN", "MỤC LỤC", "TÀI LIỆU THAM KHẢO"]:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.paragraph_format.space_before = Pt(18)
            paragraph.paragraph_format.space_after = Pt(12)
            paragraph.paragraph_format.first_line_indent = Cm(0)
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(15)
                run.font.bold = True
        # Kiểm tra nếu là đề mục cấp 1, 2, 3 (VD: 1.1, 1.1.1, 2.3...)
        elif len(p_text) > 3 and p_text[0].isdigit() and p_text[1] == '.':
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            paragraph.paragraph_format.space_before = Pt(12)
            paragraph.paragraph_format.space_after = Pt(4)
            paragraph.paragraph_format.first_line_indent = Cm(0)
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(13.5)
                run.font.bold = True
        # Nội dung thông thường
        else:
            if paragraph.alignment != WD_ALIGN_PARAGRAPH.CENTER and paragraph.alignment != WD_ALIGN_PARAGRAPH.RIGHT:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                paragraph.paragraph_format.first_line_indent = Cm(1.27)
                paragraph.paragraph_format.line_spacing = 1.3
                paragraph.paragraph_format.space_after = Pt(6)
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                if run.font.size is None or run.font.size < Pt(12) or run.font.size > Pt(14):
                    run.font.size = Pt(13)
                    
    # 3. Chuẩn hóa bảng biểu
    for table in doc.tables:
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        # Format tiêu đề bảng
        if len(table.rows) > 0:
            for cell in table.rows[0].cells:
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    for run in p.runs:
                        run.font.name = 'Times New Roman'
                        run.font.bold = True
                        run.font.size = Pt(12)
        # Format các hàng dữ liệu
        for row in table.rows[1:]:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for run in p.runs:
                        run.font.name = 'Times New Roman'
                        run.font.size = Pt(12)
                        
    doc.save(output_path)
    print(f"Đã format thành công! File xuất ra: {output_path}")
    return output_path

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Cách dùng: python format_docx.py <duong_dan_file_word.docx> [file_xuat.docx]")
        sys.exit(1)
    inp = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else None
    format_document(inp, out)
