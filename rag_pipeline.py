
import os
from io import BytesIO
import requests
import faiss
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

# Initialize AI model


# Load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Text splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)


# 1. Extract and split PDF documents
def process_pdfs(uploaded_files):

    all_chunks = []
    metadata = []

    for pdf in uploaded_files:

        reader = PdfReader(BytesIO(pdf.getvalue()))

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text() or ""

            if not text.strip():
                continue

            chunks = splitter.split_text(text)

            for chunk in chunks:
                all_chunks.append(chunk)

                metadata.append({
                    "source": pdf.name,
                    "page": page_number
                })

    if not all_chunks:
        raise ValueError("No readable text found in PDFs.")

    # 2. Generate embeddings
    embeddings = embedding_model.encode(
        all_chunks,
        convert_to_numpy=True
    ).astype("float32")

    # 3. Create FAISS vector database
    faiss.normalize_L2(embeddings)

    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)

    return index, all_chunks, metadata


# 4. Retrieve relevant chunks
def retrieve_documents(question, index, chunks, metadata):

    query_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True
    ).astype("float32")

    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(
        query_embedding,
        min(4, len(chunks))
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "text": chunks[idx],
            "source": metadata[idx]["source"],
            "page": metadata[idx]["page"],
            "score": float(score)
        })

    return results



# 5. Generate AI answer
def generate_answer(question, retrieved_docs):

    context = "\n\n".join(
        [doc["text"] for doc in retrieved_docs]
    )

    prompt = f"""
You are an HR policy assistant.

Answer the question using ONLY the context below.
If the answer is not available, say:
"This information is not available in the uploaded HR policy document."

Context:
{context}

Question:
{question}
"""

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-oss-120b",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    return result["choices"][0]["message"]["content"]
