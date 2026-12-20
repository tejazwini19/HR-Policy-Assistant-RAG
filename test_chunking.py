
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Read Pdf file
pdf_path = "data/the_nestle_hr_policy_pdf_2012.pdf"

reader = PdfReader(pdf_path)

# Extract all text
full_text = ""

for page in reader.pages:
    text = page.extract_text() or ""
    full_text += text + "\n"

# Create text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

# Split document into chunks
chunks = text_splitter.split_text(full_text)

# Display results
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\n--- CHUNK {i} ---")
    print(chunk)