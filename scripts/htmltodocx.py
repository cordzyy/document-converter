from htmldocx import HtmlToDocx
from docx import Document
import os

input_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pco.html")
output_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pco-admin-user-manual.docx")

with open(input_file, "r", encoding="utf-8") as f:
    html_content = f.read()

document = Document()
parser = HtmlToDocx()
parser.add_html_to_document(html_content, document)
document.save(output_file)

print(f"DOCX saved to {output_file}")
