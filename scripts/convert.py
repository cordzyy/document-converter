import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
import os
import json
import csv
import io
import zipfile

def csv_to_json(input_path, output_path):
    data = []
    with open(input_path, mode='r', encoding='utf-8') as csv_file:
        csv_reader = csv.DictReader(csv_file)
        for row in csv_reader:
            data.append(row)
    with open(output_path, mode='w', encoding='utf-8') as json_file:
        json.dump(data, json_file, indent=4)

def json_to_csv(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    if not isinstance(data, list):
        if isinstance(data, dict):
            data = [data]
        else:
            raise Exception("JSON content must be a list of objects or a single object.")
    
    if not data:
        raise Exception("JSON is empty.")

    headers = list(data[0].keys())
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)

def csv_to_xlsx(input_path, output_path):
    import pandas as pd
    df = pd.read_csv(input_path)
    df.to_excel(output_path, index=False, engine='xlsxwriter')

def xlsx_to_csv(input_path, output_path):
    import pandas as pd
    df = pd.read_excel(input_path)
    df.to_csv(output_path, index=False)

def xlsx_to_json(input_path, output_path):
    import pandas as pd
    df = pd.read_excel(input_path)
    df.to_json(output_path, orient='records', indent=4)

def xlsx_to_html(input_path, output_path):
    import pandas as pd
    df = pd.read_excel(input_path)
    html_table = df.to_html(classes='table-style', index=False)
    full_html = f"""<html>
<head><meta charset="utf-8"><style>
body {{ font-family: sans-serif; padding: 40px; color: #333; background: #fafafa; }}
.table-style {{ border-collapse: collapse; width: 100%; margin: 20px 0; background: white; box-shadow: 0 1px 3px rgba(0,0,0,0.1); border-radius: 4px; overflow: hidden; }}
.table-style th, .table-style td {{ padding: 12px 15px; text-align: left; border-bottom: 1px solid #e0e0e0; }}
.table-style th {{ background-color: #3b82f6; color: white; font-weight: bold; }}
.table-style tr:hover {{ background-color: #f3f4f6; }}
</style></head>
<body>{html_table}</body></html>"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_html)

def txt_to_html(input_path, output_path):
    with open(input_path, mode='r', encoding='utf-8') as txt_file:
        lines = txt_file.readlines()
    
    html_content = "<html>\n<body>\n"
    for line in lines:
        html_content += f"<p>{line.strip()}</p>\n"
    html_content += "</body>\n</html>"
    
    with open(output_path, mode='w', encoding='utf-8') as html_file:
        html_file.write(html_content)

def html_to_docx(input_path, output_path):
    from htmldocx import HtmlToDocx
    from docx import Document
    with open(input_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    document = Document()
    parser = HtmlToDocx()
    parser.add_html_to_document(html_content, document)
    document.save(output_path)

def html_to_pdf(input_path, output_path):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(f"file:///{os.path.abspath(input_path).replace(os.sep, '/')}")
        page.pdf(path=output_path, format="A4", print_background=True)
        browser.close()

def html_to_md(input_path, output_path):
    import markdownify
    with open(input_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    md_text = markdownify.markdownify(html_content, heading_style="ATX")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md_text)

def md_to_pdf(input_path, output_path):
    from playwright.sync_api import sync_playwright
    import markdown
    with open(input_path, "r", encoding="utf-8") as f:
        md_text = f.read()
    
    html_body = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])
    full_html = f"""<html>
<head><meta charset="utf-8"><style>
body {{ font-family: sans-serif; font-size: 14px; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 40px; color: #333; }}
table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
th, td {{ border: 1px solid #ddd; padding: 10px; text-align: left; }}
th {{ background: #f7f7f7; }}
pre {{ background: #f5f5f5; padding: 15px; border-radius: 4px; overflow-x: auto; font-family: monospace; }}
code {{ font-family: monospace; background: #f5f5f5; padding: 2px 4px; border-radius: 3px; }}
</style></head>
<body>{html_body}</body></html>"""
    
    # Save a temporary HTML file next to output_path to load in playwright
    temp_html = output_path + ".temp.html"
    with open(temp_html, "w", encoding="utf-8") as f:
        f.write(full_html)
    
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(f"file:///{os.path.abspath(temp_html).replace(os.sep, '/')}")
            page.pdf(path=output_path, format="A4", print_background=True)
            browser.close()
    finally:
        if os.path.exists(temp_html):
            os.remove(temp_html)

def md_to_html(input_path, output_path):
    import markdown
    with open(input_path, "r", encoding="utf-8") as f:
        md_text = f.read()
    html_body = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])
    full_html = f"""<html>
<head><meta charset="utf-8"><style>
body {{ font-family: sans-serif; font-size: 14px; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 40px; color: #333; }}
table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
th, td {{ border: 1px solid #ddd; padding: 10px; text-align: left; }}
th {{ background: #f7f7f7; }}
pre {{ background: #f5f5f5; padding: 15px; border-radius: 4px; overflow-x: auto; font-family: monospace; }}
code {{ font-family: monospace; background: #f5f5f5; padding: 2px 4px; border-radius: 3px; }}
</style></head>
<body>{html_body}</body></html>"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_html)

def md_to_docx(input_path, output_path):
    import markdown
    from htmldocx import HtmlToDocx
    from docx import Document
    with open(input_path, "r", encoding="utf-8") as f:
        md_text = f.read()
    html_body = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])
    
    document = Document()
    parser = HtmlToDocx()
    parser.add_html_to_document(html_body, document)
    document.save(output_path)

def pdf_to_txt(input_path, output_path):
    from pypdf import PdfReader
    reader = PdfReader(input_path)
    text = "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

def pdf_to_docx(input_path, output_path):
    try:
        from pdf2docx import Converter
        cv = Converter(input_path)
        cv.convert(output_path, start=0, end=None)
        cv.close()
    except Exception as e:
        # Fallback to layout-preserving docx creation using PyMuPDF dict extraction
        import fitz  # PyMuPDF
        from docx import Document
        from docx.shared import Pt, Inches, RGBColor
        import io
        
        doc = Document()
        pdf = fitz.open(input_path)
        
        for page in pdf:
            page_dict = page.get_text("dict")
            for block in page_dict["blocks"]:
                if block["type"] == 0:  # text block
                    # Compute left indent: map bbox[0] to Inches
                    # 54pt is standard 0.75" margin
                    bbox = block["bbox"]
                    p = doc.add_paragraph()
                    p.paragraph_format.left_indent = Inches(max(0.0, (bbox[0] - 54.0) / 72.0))
                    
                    first_line = True
                    for line in block["lines"]:
                        if not first_line:
                            p = doc.add_paragraph()
                            p.paragraph_format.left_indent = Inches(max(0.0, (bbox[0] - 54.0) / 72.0))
                        else:
                            first_line = False
                            
                        for span in line["spans"]:
                            run = p.add_run()
                            run.text = span["text"]
                            run.font.size = Pt(span["size"])
                            run.font.name = span["font"]
                            
                            flags = span["flags"]
                            font_name = span["font"].lower()
                            run.font.bold = bool(flags & 2) or "bold" in font_name
                            run.font.italic = bool(flags & 1) or "italic" in font_name
                            
                            color_val = span["color"]
                            r = (color_val >> 16) & 255
                            g = (color_val >> 8) & 255
                            b = color_val & 255
                            run.font.color.rgb = RGBColor(r, g, b)
                elif block["type"] == 1:  # image block
                    try:
                        img_bytes = block["image"]
                        img_stream = io.BytesIO(img_bytes)
                        doc.add_picture(img_stream, width=Inches(3.0))
                    except Exception:
                        pass
        doc.save(output_path)

def pdf_to_html(input_path, output_path):
    import fitz  # PyMuPDF
    pdf = fitz.open(input_path)
    html_pages = []
    for page in pdf:
        html_pages.append(page.get_text("html"))
    
    full_html = "<html><head><meta charset='utf-8'><title>PDF Export</title></head><body style='background:#f1f5f9; padding:40px; display:flex; flex-direction:column; align-items:center; gap:30px;'>"
    for idx, p_html in enumerate(html_pages):
        full_html += f"<div style='background:white; box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1); border-radius:12px; padding:40px; max-width:800px; width:100%; position:relative;'>{p_html}</div>"
    full_html += "</body></html>"
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_html)

def pdf_to_images(input_path, output_path, conversion_type):
    import fitz  # PyMuPDF
    from PIL import Image
    import io
    pdf = fitz.open(input_path)
    
    target_ext = "png"
    if "_" in conversion_type:
        target_ext = conversion_type.split("_")[-1].lower()
        
    save_fmt = target_ext.upper()
    if save_fmt == "JPG":
        save_fmt = "JPEG"
        
    # If single page or target output is not a zip, save page 1 directly
    if len(pdf) == 1 or not output_path.lower().endswith(".zip"):
        page = pdf[0]
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
        if save_fmt != "PNG":
            img = Image.open(io.BytesIO(pix.tobytes("png")))
            if save_fmt == "JPEG" and img.mode in ("RGBA", "LA", "P"):
                img = img.convert("RGB")
            img.save(output_path, format=save_fmt)
        else:
            pix.save(output_path)
    else:
        # Multi-page PDF, outputting to a zip
        with zipfile.ZipFile(output_path, 'w') as zipf:
            for idx in range(len(pdf)):
                page = pdf[idx]
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
                png_bytes = pix.tobytes("png")
                if save_fmt != "PNG":
                    with Image.open(io.BytesIO(png_bytes)) as img:
                        if save_fmt == "JPEG" and img.mode in ("RGBA", "LA", "P"):
                            img = img.convert("RGB")
                        out_io = io.BytesIO()
                        img.save(out_io, format=save_fmt)
                        img_data = out_io.getvalue()
                else:
                    img_data = png_bytes
                zipf.writestr(f"page_{idx+1}.{target_ext}", img_data)

def pdf_to_pptx(input_path, output_path):
    import fitz  # PyMuPDF
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    import io
    
    pdf = fitz.open(input_path)
    prs = Presentation()
    blank_layout = prs.slide_layouts[6]
    
    # Set slide size dynamically to match PDF page size once (based on page 1)
    if len(pdf) > 0:
        prs.slide_width = Inches(pdf[0].rect.width / 72.0)
        prs.slide_height = Inches(pdf[0].rect.height / 72.0)
        
    for page_num in range(len(pdf)):
        page = pdf[page_num]
        slide = prs.slides.add_slide(blank_layout)
        
        # Get page content hierarchy
        page_dict = page.get_text("dict")
        
        for block in page_dict["blocks"]:
            if block["type"] == 0:  # Text block
                bbox = block["bbox"]
                left = Inches(bbox[0] / 72.0)
                top = Inches(bbox[1] / 72.0)
                width = Inches((bbox[2] - bbox[0]) / 72.0)
                height = Inches((bbox[3] - bbox[1]) / 72.0)
                
                # Add native textbox
                txBox = slide.shapes.add_textbox(left, top, width, height)
                tf = txBox.text_frame
                tf.word_wrap = True
                tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
                
                first_line = True
                for line in block["lines"]:
                    if first_line:
                        p = tf.paragraphs[0]
                        first_line = False
                    else:
                        p = tf.add_paragraph()
                    
                    for span in line["spans"]:
                        run = p.add_run()
                        run.text = span["text"]
                        run.font.size = Pt(span["size"])
                        run.font.name = span["font"]
                        
                        flags = span["flags"]
                        font_name = span["font"].lower()
                        run.font.bold = bool(flags & 2) or "bold" in font_name
                        run.font.italic = bool(flags & 1) or "italic" in font_name
                        
                        color_val = span["color"]
                        r = (color_val >> 16) & 255
                        g = (color_val >> 8) & 255
                        b = color_val & 255
                        run.font.color.rgb = RGBColor(r, g, b)
            
            elif block["type"] == 1:  # Image block
                try:
                    bbox = block["bbox"]
                    left = Inches(bbox[0] / 72.0)
                    top = Inches(bbox[1] / 72.0)
                    width = Inches((bbox[2] - bbox[0]) / 72.0)
                    height = Inches((bbox[3] - bbox[1]) / 72.0)
                    
                    img_bytes = block["image"]
                    img_stream = io.BytesIO(img_bytes)
                    slide.shapes.add_picture(img_stream, left, top, width, height)
                except Exception:
                    pass
                    
    pdf.close()
    prs.save(output_path)

def pptx_to_txt(input_path, output_path):
    from pptx import Presentation
    prs = Presentation(input_path)
    text_runs = []
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text:
                text_runs.append(shape.text)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(text_runs))

def safe_get_rgb(color_obj):
    try:
        if not color_obj:
            return None
        if isinstance(color_obj, tuple):
            return color_obj
        c_type = None
        if hasattr(color_obj, "type"):
            c_type = color_obj.type
        elif hasattr(color_obj, "color_type"):
            c_type = color_obj.color_type
            
        if c_type == 1 or str(c_type) == "RGB (1)":
            return color_obj.rgb
    except Exception:
        pass
    return None

def pptx_to_high_fidelity_html(input_path, output_path, for_pdf=False):
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    from pptx.enum.text import PP_ALIGN
    import base64
    import os
    
    prs = Presentation(input_path)
    
    # 1 Inch = 914400 EMUs = 72 points
    slide_width_pt = prs.slide_width / 12700
    slide_height_pt = prs.slide_height / 12700
    
    slide_width_in = prs.slide_width / 914400
    slide_height_in = prs.slide_height / 914400
    
    html = ["<html><head><meta charset='utf-8'>"]
    
    # Add beautiful CSS styling
    html.append(f"""
<style>
@page {{
    size: {slide_width_in:.4f}in {slide_height_in:.4f}in;
    margin: 0;
}}
body {{
    margin: 0;
    padding: 0;
    font-family: 'Segoe UI', Arial, sans-serif;
    background-color: { "#ffffff" if for_pdf else "#0f172a" };
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
}}
.slides-container {{
    display: flex;
    flex-direction: column;
    gap: { "0px" if for_pdf else "40px" };
    width: 100%;
    align-items: center;
    padding: { "0px" if for_pdf else "40px 0" };
}}
.slide {{
    position: relative;
    width: {slide_width_pt:.2f}pt;
    height: {slide_height_pt:.2f}pt;
    overflow: hidden;
    box-sizing: border-box;
    page-break-after: always;
    break-after: page;
    background-color: #ffffff;
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    { "" if for_pdf else "box-shadow: 0 10px 25px rgba(0,0,0,0.5); border-radius: 12px; border: 1px solid #334155;" }
}}
.textbox {{
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    overflow: hidden;
    word-wrap: break-word;
    white-space: pre-wrap;
}}
.paragraph {{
    margin: 0;
    padding: 0;
    line-height: 1.25;
}}
.table-shape {{
    border-collapse: collapse;
    box-sizing: border-box;
}}
.table-shape td {{
    border: 1px solid #cbd5e1;
    padding: 8px;
    vertical-align: top;
}}
.slide-number {{
    position: absolute;
    bottom: 12pt;
    right: 15pt;
    font-size: 10pt;
    color: #94a3b8;
    z-index: 100;
}}
</style>
</head>
<body>
<div class='slides-container'>
""")
    
    for idx, slide in enumerate(prs.slides):
        # Determine background fill
        bg_style = ""
        bg_color = None
        
        # Check active slide background
        try:
            fill = slide.background.fill
            if fill.type == 1: # Solid fill
                rgb = safe_get_rgb(fill.fore_color)
                if rgb:
                    bg_color = f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
        except Exception:
            pass
            
        # Fallback to layout background if slide has none
        if not bg_color:
            try:
                fill = slide.slide_layout.background.fill
                if fill.type == 1:
                    rgb = safe_get_rgb(fill.fore_color)
                    if rgb:
                        bg_color = f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
            except Exception:
                pass
                
        # Fallback to master background
        if not bg_color:
            try:
                fill = slide.slide_layout.slide_master.background.fill
                if fill.type == 1:
                    rgb = safe_get_rgb(fill.fore_color)
                    if rgb:
                        bg_color = f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
            except Exception:
                pass
                
        if bg_color:
            bg_style = f"background-color: {bg_color};"
        else:
            bg_style = "background-color: #ffffff;"
            
        html.append(f"<div class='slide' style='{bg_style}'>")
        
        # Add a slide number indicator for web-view (non-PDF)
        if not for_pdf:
            html.append(f"<div class='slide-number'>Slide {idx+1} of {len(prs.slides)}</div>")
            
        # Extract and position shapes
        for shape in slide.shapes:
            if not shape.width or not shape.height:
                continue
                
            left_pt = shape.left / 12700
            top_pt = shape.top / 12700
            width_pt = shape.width / 12700
            height_pt = shape.height / 12700
            
            # Position styling
            pos_style = f"position: absolute; left: {left_pt:.2f}pt; top: {top_pt:.2f}pt; width: {width_pt:.2f}pt; height: {height_pt:.2f}pt;"
            
            # Try to get background fill for rectangles/banners
            try:
                if hasattr(shape, "fill") and shape.fill.type == 1: # Solid
                    fill_rgb = safe_get_rgb(shape.fill.fore_color)
                    if fill_rgb:
                        pos_style += f" background-color: #{fill_rgb[0]:02x}{fill_rgb[1]:02x}{fill_rgb[2]:02x};"
            except Exception:
                pass
                
            # Try to get border styling
            try:
                if hasattr(shape, "line") and shape.line.color:
                    line_rgb = safe_get_rgb(shape.line.color)
                    if line_rgb:
                        line_width = max(0.5, shape.line.width.pt) if shape.line.width else 1.0
                        pos_style += f" border: {line_width:.1f}pt solid #{line_rgb[0]:02x}{line_rgb[1]:02x}{line_rgb[2]:02x};"
            except Exception:
                pass
            
            is_picture = (shape.shape_type == MSO_SHAPE_TYPE.PICTURE) or hasattr(shape, "image")
            
            if is_picture:
                try:
                    image = shape.image
                    img_bytes = image.blob
                    content_type = image.content_type
                    if not content_type:
                        content_type = "image/png"
                    base64_data = base64.b64encode(img_bytes).decode("utf-8")
                    data_url = f"data:{content_type};base64,{base64_data}"
                    
                    html.append(f"<img src='{data_url}' style='{pos_style} object-fit: fill;' />")
                except Exception as e:
                    print(f"Skipping image: {e}")
                    
            elif shape.has_table:
                table = shape.table
                html.append(f"<table class='table-shape' style='{pos_style}'>")
                for row in table.rows:
                    html.append("<tr>")
                    for cell in row.cells:
                        cell_text_html = []
                        for paragraph in cell.text_frame.paragraphs:
                            p_align = "left"
                            if paragraph.alignment == PP_ALIGN.CENTER: p_align = "center"
                            elif paragraph.alignment == PP_ALIGN.RIGHT: p_align = "right"
                            elif paragraph.alignment == PP_ALIGN.JUSTIFY: p_align = "justify"
                            
                            p_style = f"text-align: {p_align};"
                            cell_text_html.append(f"<div class='paragraph' style='{p_style}'>")
                            
                            for run in paragraph.runs:
                                r_style = ""
                                
                                font_size_pt = 14
                                if run.font.size:
                                    font_size_pt = run.font.size.pt
                                elif paragraph.font.size:
                                    font_size_pt = paragraph.font.size.pt
                                r_style += f"font-size: {font_size_pt:.1f}pt;"
                                    
                                font_name = "Segoe UI"
                                if run.font.name:
                                    font_name = run.font.name
                                elif paragraph.font.name:
                                    font_name = paragraph.font.name
                                r_style += f"font-family: '{font_name}', Arial, sans-serif;"
                                
                                if run.font.bold:
                                    r_style += "font-weight: bold;"
                                if run.font.italic:
                                    r_style += "font-style: italic;"
                                    
                                c = None
                                if run.font.color:
                                    c = safe_get_rgb(run.font.color)
                                if not c and paragraph.font.color:
                                    c = safe_get_rgb(paragraph.font.color)
                                    
                                if c:
                                    r_style += f"color: #{c[0]:02x}{c[1]:02x}{c[2]:02x};"
                                else:
                                    r_style += "color: #334155;"
                                    
                                escaped_text = run.text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                                cell_text_html.append(f"<span style='{r_style}'>{escaped_text}</span>")
                            
                            cell_text_html.append("</div>")
                        
                        html.append(f"<td>{''.join(cell_text_html)}</td>")
                    html.append("</tr>")
                html.append("</table>")
                
            elif shape.has_text_frame:
                tf = shape.text_frame
                pos_style += " padding: 5pt;"
                html.append(f"<div class='textbox' style='{pos_style}'>")
                
                for paragraph in tf.paragraphs:
                    p_align = "left"
                    if paragraph.alignment == PP_ALIGN.CENTER: p_align = "center"
                    elif paragraph.alignment == PP_ALIGN.RIGHT: p_align = "right"
                    elif paragraph.alignment == PP_ALIGN.JUSTIFY: p_align = "justify"
                    
                    p_style = f"text-align: {p_align};"
                    html.append(f"<div class='paragraph' style='{p_style}'>")
                    
                    for run in paragraph.runs:
                        r_style = ""
                        
                        font_size_pt = 16
                        if run.font.size:
                            font_size_pt = run.font.size.pt
                        elif paragraph.font.size:
                            font_size_pt = paragraph.font.size.pt
                        r_style += f"font-size: {font_size_pt:.1f}pt;"
                            
                        font_name = "Segoe UI"
                        if run.font.name:
                            font_name = run.font.name
                        elif paragraph.font.name:
                            font_name = paragraph.font.name
                        r_style += f"font-family: '{font_name}', Arial, sans-serif;"
                        
                        if run.font.bold:
                            r_style += "font-weight: bold;"
                        if run.font.italic:
                            r_style += "font-style: italic;"
                            
                        c = None
                        if run.font.color:
                            c = safe_get_rgb(run.font.color)
                        if not c and paragraph.font.color:
                            c = safe_get_rgb(paragraph.font.color)
                            
                        if c:
                            r_style += f"color: #{c[0]:02x}{c[1]:02x}{c[2]:02x};"
                        else:
                            r_style += "color: #1e293b;"
                            
                        escaped_text = run.text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                        html.append(f"<span style='{r_style}'>{escaped_text}</span>")
                        
                    html.append("</div>")
                html.append("</div>")
                
        html.append("</div>") # End slide
        
    html.append("</div></body></html>")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("".join(html))

def pptx_to_pdf(input_path, output_path):
    try:
        import comtypes.client
        powerpoint = comtypes.client.CreateObject("Powerpoint.Application")
        powerpoint.Visible = True
        
        abs_in = os.path.abspath(input_path)
        abs_out = os.path.abspath(output_path)
        
        deck = powerpoint.Presentations.Open(abs_in)
        deck.SaveAs(abs_out, 32)  # 32 is the format code for PDF
        deck.Close()
        powerpoint.Quit()
    except Exception as e:
        print(f"comtypes PowerPoint failed ({e}), running high-fidelity cross-platform HTML rendering fallback...")
        temp_html = output_path + ".temp.html"
        try:
            pptx_to_high_fidelity_html(input_path, temp_html, for_pdf=True)
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                browser = p.chromium.launch()
                page = browser.new_page()
                page.goto(f"file:///{os.path.abspath(temp_html).replace(os.sep, '/')}")
                page.wait_for_load_state("networkidle")
                
                from pptx import Presentation
                prs = Presentation(input_path)
                slide_width_in = prs.slide_width / 914400
                slide_height_in = prs.slide_height / 914400
                
                page.pdf(
                    path=output_path, 
                    width=f"{slide_width_in:.4f}in", 
                    height=f"{slide_height_in:.4f}in", 
                    print_background=True,
                    margin={"top": "0in", "bottom": "0in", "left": "0in", "right": "0in"}
                )
                browser.close()
        finally:
            if os.path.exists(temp_html):
                os.remove(temp_html)

def pptx_to_docx(input_path, output_path):
    from pptx import Presentation
    from docx import Document
    prs = Presentation(input_path)
    doc = Document()
    doc.add_heading("PowerPoint Slides Outline", level=1)
    
    for idx, slide in enumerate(prs.slides):
        doc.add_heading(f"Slide {idx + 1}", level=2)
        
        if slide.shapes.title:
            doc.add_heading(slide.shapes.title.text.strip(), level=3)
            
        for shape in slide.shapes:
            if shape == slide.shapes.title or not shape.has_text_frame:
                continue
            for p in shape.text_frame.paragraphs:
                text = p.text.strip()
                if not text:
                    continue
                if p.level > 0:
                    doc.add_paragraph(text, style='List Bullet')
                else:
                    doc.add_paragraph(text)
    doc.save(output_path)

def pptx_to_html(input_path, output_path):
    pptx_to_high_fidelity_html(input_path, output_path, for_pdf=False)

def docx_to_txt(input_path, output_path):
    from docx import Document
    doc = Document(input_path)
    text = "\n".join([p.text for p in doc.paragraphs if p.text])
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

def docx_to_html(input_path, output_path):
    from docx import Document
    from docx.text.paragraph import Paragraph as ParagraphType
    from docx.table import Table as TableType
    
    doc = Document(input_path)
    html = ["<html><head><meta charset='utf-8'><style>body{font-family:sans-serif;line-height:1.6;max-width:800px;margin:0 auto;padding:40px;color:#333;}table{border-collapse:collapse;width:100%;margin:20px 0;}th,td{border:1px solid #ddd;padding:10px;text-align:left;}th{background:#f7f7f7;font-weight:bold;}ul,ol{padding-left:20px;}h1,h2,h3{color:#111;margin-top:24px;}p{margin:12px 0;}</style></head><body>"]
    
    in_list = False
    
    for element in doc.element.body:
        if element.tag.endswith('p'):
            p = ParagraphType(element, doc)
            style_name = p.style.name.lower() if p.style else ""
            
            p_html = ""
            for run in p.runs:
                run_text = run.text
                if not run_text:
                    continue
                run_text = run_text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                if run.bold: run_text = f"<strong>{run_text}</strong>"
                if run.italic: run_text = f"<em>{run_text}</em>"
                if run.underline: run_text = f"<u>{run_text}</u>"
                p_html += run_text
            
            if not p_html.strip():
                continue
            
            is_list = "list" in style_name or p._p.get_or_add_pPr().numPr is not None
            
            if is_list:
                if not in_list:
                    html.append("<ul>")
                    in_list = True
                html.append(f"<li>{p_html}</li>")
            else:
                if in_list:
                    html.append("</ul>")
                    in_list = False
                
                if "heading 1" in style_name:
                    html.append(f"<h1>{p_html}</h1>")
                elif "heading 2" in style_name:
                    html.append(f"<h2>{p_html}</h2>")
                elif "heading 3" in style_name:
                    html.append(f"<h3>{p_html}</h3>")
                else:
                    html.append(f"<p>{p_html}</p>")
                    
        elif element.tag.endswith('tbl'):
            if in_list:
                html.append("</ul>")
                in_list = False
                
            tbl = TableType(element, doc)
            html.append("<table>")
            for r_idx, row in enumerate(tbl.rows):
                html.append("<tr>")
                for cell in row.cells:
                    cell_html = []
                    for cell_p in cell.paragraphs:
                        cell_p_text = ""
                        for run in cell_p.runs:
                            run_text = run.text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                            if run.bold: run_text = f"<strong>{run_text}</strong>"
                            if run.italic: run_text = f"<em>{run_text}</em>"
                            cell_p_text += run_text
                        if cell_p_text.strip():
                            cell_html.append(cell_p_text)
                    cell_content = "<br>".join(cell_html)
                    tag = "th" if r_idx == 0 else "td"
                    html.append(f"<{tag}>{cell_content}</{tag}>")
                html.append("</tr>")
            html.append("</table>")
            
    if in_list:
        html.append("</ul>")
        
    html.append("</body></html>")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("".join(html))

def docx_to_md(input_path, output_path):
    from docx import Document
    from docx.text.paragraph import Paragraph as ParagraphType
    from docx.table import Table as TableType
    
    doc = Document(input_path)
    md = []
    
    for element in doc.element.body:
        if element.tag.endswith('p'):
            p = ParagraphType(element, doc)
            style_name = p.style.name.lower() if p.style else ""
            
            p_md = ""
            for run in p.runs:
                run_text = run.text
                if not run_text:
                    continue
                if run.bold: run_text = f"**{run_text}**"
                if run.italic: run_text = f"*{run_text}*"
                if run.underline: run_text = f"<u>{run_text}</u>"
                p_md += run_text
            
            if not p_md.strip():
                continue
            
            is_list = "list" in style_name or p._p.get_or_add_pPr().numPr is not None
            
            if is_list:
                md.append(f"- {p_md}")
            elif "heading 1" in style_name:
                md.append(f"\n# {p_md}\n")
            elif "heading 2" in style_name:
                md.append(f"\n## {p_md}\n")
            elif "heading 3" in style_name:
                md.append(f"\n### {p_md}\n")
            else:
                md.append(f"\n{p_md}\n")
                
        elif element.tag.endswith('tbl'):
            tbl = TableType(element, doc)
            md.append("")
            for r_idx, row in enumerate(tbl.rows):
                row_cells = []
                for cell in row.cells:
                    cell_text = " ".join([p.text.strip() for p in cell.paragraphs if p.text.strip()])
                    row_cells.append(cell_text)
                
                md.append("| " + " | ".join(row_cells) + " |")
                if r_idx == 0:
                    md.append("| " + " | ".join(["---"] * len(row_cells)) + " |")
            md.append("")
            
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))

def docx_to_pdf(input_path, output_path):
    try:
        # Try MS Word via comtypes on Windows
        import comtypes.client
        word = comtypes.client.CreateObject("Word.Application")
        word.Visible = False
        
        abs_in = os.path.abspath(input_path)
        abs_out = os.path.abspath(output_path)
        
        doc = word.Documents.Open(abs_in)
        doc.SaveAs(abs_out, 17)  # 17 is wdFormatPDF
        doc.Close()
        word.Quit()
    except Exception:
        # Cross-platform fallback: convert docx to html, then html to pdf via playwright
        temp_html = output_path + ".temp.html"
        docx_to_html(input_path, temp_html)
        try:
            html_to_pdf(temp_html, output_path)
        finally:
            if os.path.exists(temp_html):
                os.remove(temp_html)

def html_to_txt(input_path, output_path):
    from bs4 import BeautifulSoup
    with open(input_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    soup = BeautifulSoup(html_content, "html.parser")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(soup.get_text(separator='\n', strip=True))

def image_convert(input_path, output_path, out_format):
    from PIL import Image
    import pillow_heif
    pillow_heif.register_heif_opener()
    
    with Image.open(input_path) as img:
        # Handle transparency conversion for JPEG
        if out_format.upper() in ["JPG", "JPEG"] and img.mode in ("RGBA", "LA", "P"):
            img = img.convert("RGB")
        
        if out_format.upper() == "ICO":
            img = img.resize((256, 256))
            
        save_fmt = out_format.upper()
        if save_fmt == "JPG":
            save_fmt = "JPEG"
        elif save_fmt == "HEIC":
            try:
                pillow_heif.register_heif_writer()
            except AttributeError:
                pass
            save_fmt = "HEIF"
            
        img.save(output_path, format=save_fmt)

def image_to_pdf(input_path, output_path):
    from PIL import Image
    import pillow_heif
    pillow_heif.register_heif_opener()
    
    with Image.open(input_path) as img:
        img.convert("RGB").save(output_path, format="PDF")

def image_to_txt(input_path, output_path):
    # Try importing easyocr first
    try:
        import easyocr
        import numpy as np
        from PIL import Image
        import pillow_heif
        pillow_heif.register_heif_opener()
        
        with Image.open(input_path) as img:
            img_rgb = img.convert("RGB")
            img_np = np.array(img_rgb)
            
            reader = easyocr.Reader(['en'])
            results = reader.readtext(img_np, detail=0)
            text = "\n".join(results)
    except Exception as easyocr_err:
        # Fallback to pytesseract
        try:
            import pytesseract
            from PIL import Image
            import pillow_heif
            pillow_heif.register_heif_opener()
            
            with Image.open(input_path) as img:
                text = pytesseract.image_to_string(img)
        except Exception as tesseract_err:
            raise Exception(f"OCR failed. easyocr error: {str(easyocr_err)}. tesseract error: {str(tesseract_err)}")
            
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python convert.py <input_format_to_output_format> <input_path> <output_path>")
        sys.exit(1)
        
    conversion_type = sys.argv[1]
    input_path = sys.argv[2]
    output_path = sys.argv[3]
    
    if not os.path.exists(input_path):
        print(f"Error: Input file {input_path} does not exist.")
        sys.exit(1)
        
    try:
        if conversion_type == "csv_to_json": csv_to_json(input_path, output_path)
        elif conversion_type == "json_to_csv": json_to_csv(input_path, output_path)
        elif conversion_type == "csv_to_xlsx": csv_to_xlsx(input_path, output_path)
        elif conversion_type == "xlsx_to_csv": xlsx_to_csv(input_path, output_path)
        elif conversion_type == "xlsx_to_json": xlsx_to_json(input_path, output_path)
        elif conversion_type == "xlsx_to_html": xlsx_to_html(input_path, output_path)
        
        elif conversion_type == "txt_to_html": txt_to_html(input_path, output_path)
        elif conversion_type == "html_to_docx": html_to_docx(input_path, output_path)
        elif conversion_type == "html_to_pdf": html_to_pdf(input_path, output_path)
        elif conversion_type == "html_to_txt": html_to_txt(input_path, output_path)
        elif conversion_type == "html_to_md": html_to_md(input_path, output_path)
        
        elif conversion_type == "md_to_pdf": md_to_pdf(input_path, output_path)
        elif conversion_type == "md_to_html": md_to_html(input_path, output_path)
        elif conversion_type == "md_to_docx": md_to_docx(input_path, output_path)
        
        elif conversion_type == "pdf_to_txt": pdf_to_txt(input_path, output_path)
        elif conversion_type == "pdf_to_docx": pdf_to_docx(input_path, output_path)
        elif conversion_type == "pdf_to_html": pdf_to_html(input_path, output_path)
        elif conversion_type == "pdf_to_pptx": pdf_to_pptx(input_path, output_path)
        elif conversion_type in ["pdf_to_png", "pdf_to_jpg", "pdf_to_jpeg", "pdf_to_webp"]: pdf_to_images(input_path, output_path, conversion_type)
        
        elif conversion_type == "pptx_to_txt": pptx_to_txt(input_path, output_path)
        elif conversion_type == "pptx_to_pdf": pptx_to_pdf(input_path, output_path)
        elif conversion_type == "pptx_to_docx": pptx_to_docx(input_path, output_path)
        elif conversion_type == "pptx_to_html": pptx_to_html(input_path, output_path)
        
        elif conversion_type == "docx_to_txt": docx_to_txt(input_path, output_path)
        elif conversion_type == "docx_to_html": docx_to_html(input_path, output_path)
        elif conversion_type == "docx_to_md": docx_to_md(input_path, output_path)
        elif conversion_type == "docx_to_pdf": docx_to_pdf(input_path, output_path)
        
        # Image conversions (including HEIC and outputting to PDF)
        elif conversion_type.endswith("_to_pdf") and conversion_type.split("_")[0] in ["png", "jpg", "jpeg", "webp", "bmp", "tiff", "gif", "heic"]:
            image_to_pdf(input_path, output_path)
        elif conversion_type.endswith("_to_txt") and conversion_type.split("_")[0] in ["png", "jpg", "jpeg", "webp", "bmp", "tiff", "gif", "heic"]:
            image_to_txt(input_path, output_path)
        elif "_to_" in conversion_type:
            parts = conversion_type.split("_to_")
            if len(parts) == 2:
                from_fmt, to_fmt = parts[0], parts[1]
                valid_fmts = ["png", "jpg", "jpeg", "webp", "bmp", "tiff", "gif", "ico", "heic"]
                if from_fmt in valid_fmts and to_fmt in valid_fmts:
                    image_convert(input_path, output_path, to_fmt)
                else:
                    raise Exception(f"Unsupported formats in image conversion '{conversion_type}'")
        else:
            print(f"Error: Unsupported conversion type '{conversion_type}'")
            sys.exit(1)
            
        print(f"Success: Converted {input_path} to {output_path}")
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error: Conversion failed - {str(e)}")
        sys.exit(1)
