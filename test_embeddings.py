
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

# 1. Read HR PDF
pdf_path = "data/the_nestle_hr_policy_pdf_2012.pdf"

reader = PdfReader(pdf_path)

full_text = ""

for page in reader.pages:
    full_text += (page.extract_text() or "") + "\n"

print("PDF text extracted successfully!")

# 2. Split text into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_text(full_text)

print("Total chunks:", len(chunks))

# 3. Load embedding model
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

# 4. Convert chunks into embeddings
embeddings = model.encode(chunks)

# 5. Display results
print("\nEmbedding generation successful!")

print("Number of chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)

print("\nFirst embedding:")
print(embeddings[0])