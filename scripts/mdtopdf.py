import markdown
from xhtml2pdf import pisa
import io

md_text = open("gazette.md", encoding="utf-8").read()

html_body = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])

full_html = f"""<html>
<head><meta charset="utf-8"><style>
body {{ font-family: sans-serif; font-size: 12px; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #ccc; padding: 6px; text-align: left; }}
th {{ background: #f0f0f0; }}
pre {{ background: #f5f5f5; padding: 8px; }}
code {{ font-family: monospace; }}
</style></head>
<body>{html_body}</body></html>"""

with open("gazette-technical-documentation.pdf", "wb") as f:
    pisa.CreatePDF(io.StringIO(full_html), dest=f)