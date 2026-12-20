
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# 1. Read HR PDF
pdf_path = "data/the_nestle_hr_policy_pdf_2012.pdf"

reader = PdfReader(pdf_path)

chunks = []
metadata = []

# 2. Extract and split each page
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

for page_number, page in enumerate(reader.pages, start=1):

    text = page.extract_text() or ""

    if not text.strip():
        continue

    page_chunks = splitter.split_text(text)

    for chunk in page_chunks:
        chunks.append(chunk)
        metadata.append({
            "page": page_number
        })

print("Total chunks:", len(chunks))

# 3. Generate embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(
    chunks,
    convert_to_numpy=True
).astype("float32")

# 4. Normalize embeddings
faiss.normalize_L2(embeddings)

# 5. Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

index.add(embeddings)

print("FAISS database created successfully!")

print("Total vectors stored:", index.ntotal)

# 6. Ask a question
question = input("\nEnter your HR question: ")

# 7. Convert question into embedding
question_embedding = model.encode(
    [question],
    convert_to_numpy=True
).astype("float32")

faiss.normalize_L2(question_embedding)

# 8. Search relevant chunks
scores, indices = index.search(
    question_embedding,
    min(3, len(chunks))
)

# 9. Display search results
print("\nRelevant HR information:")

for score, idx in zip(scores[0], indices[0]):

    if idx == -1:
        continue

    print("\n-----------------------")
    print("Similarity score:", round(float(score), 3))
    print("PDF page:", metadata[idx]["page"])
    print("Retrieved text:")
    print(chunks[idx])
