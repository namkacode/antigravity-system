import sys, io, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml import parse_xml

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def add_morph_transition(slide):
    xml_str = '''
    <mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
      <mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159">
        <p:transition spd="slow" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" p14:dur="2000">
          <p159:morph option="byObject"/>
        </p:transition>
      </mc:Choice>
      <mc:Fallback>
        <p:transition spd="slow"><p:fade/></p:transition>
      </mc:Fallback>
    </mc:AlternateContent>
    '''
    try:
        transition = parse_xml(xml_str)
        slide._element.insert(-1, transition)
    except Exception:
        pass

def set_dark_bg(slide):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(10, 10, 20)

def create_morph_presentation(title, subtitle, slides_data, output_path):
    prs = Presentation()
    prs.slide_width = Emu(12192000)
    prs.slide_height = Emu(6858000)
    blank_layout = prs.slide_layouts[6]

    neon_blue = RGBColor(0, 255, 255)
    neon_purple = RGBColor(180, 0, 255)
    white = RGBColor(255, 255, 255)

    # Slide 1: Intro
    s1 = prs.slides.add_slide(blank_layout)
    set_dark_bg(s1)
    add_morph_transition(s1)

    gate_s1 = s1.shapes.add_shape(9, Inches(5.33), Inches(2.5), Inches(2.66), Inches(2.5))
    gate_s1.name = "!!Gateway"
    gate_s1.fill.solid()
    gate_s1.fill.fore_color.rgb = neon_blue

    title1 = s1.shapes.add_textbox(Inches(2), Inches(0.5), Inches(9.3), Inches(1.5))
    title1.name = "!!MainTitle"
    p = title1.text_frame.paragraphs[0]
    p.text = title.upper()
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = white
    p.alignment = PP_ALIGN.CENTER

    sub1 = s1.shapes.add_textbox(Inches(2), Inches(5.5), Inches(9.3), Inches(1))
    sub1.name = "!!SubTitle"
    p = sub1.text_frame.paragraphs[0]
    p.text = subtitle.upper()
    p.font.size = Pt(28)
    p.font.color.rgb = neon_purple
    p.alignment = PP_ALIGN.CENTER

    prs.save(output_path)
    print(f"Presentation saved to: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        out = sys.argv[1]
    else:
        out = "Morph_Presentation.pptx"
    create_morph_presentation("Tiêu Đề Thuyết Trình", "Phụ Đề Báo Cáo", [], out)
