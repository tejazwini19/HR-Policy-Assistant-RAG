
from pypdf import PdfReader

pdf_path = "data/the_nestle_hr_policy_pdf_2012.pdf"

reader = PdfReader(pdf_path)

print("PDF opened successfully!")
print("Total pages:", len(reader.pages))

for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""

    print(f"\n--- PAGE {page_number} ---")
    print(text)
