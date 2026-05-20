from playwright.sync_api import sync_playwright
import os

input_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gazette.html")
output_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gazette-admin-user-manual.pdf")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(f"file:///{input_file.replace(os.sep, '/')}")
    page.pdf(path=output_file, format="A4", print_background=True)
    browser.close()

print(f"PDF saved to {output_file}")
