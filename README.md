# HR Policy Assistant – RAG-Based PDF Question Answering System

An AI-powered HR Policy Assistant that helps users retrieve relevant information from HR policy documents and answer questions using Retrieval-Augmented Generation (RAG).

## 📌 Project Overview

Understanding lengthy HR policy documents can be time-consuming. Employees often need to search through multiple pages to find specific information about company policies, leave benefits, and other HR-related topics.

The HR Policy Assistant simplifies this process by allowing users to ask questions in natural language and receive answers based on the content of uploaded HR policy PDF documents.


## System Architecture

The HR Policy Assistant follows a Retrieval-Augmented Generation (RAG) workflow.

```mermaid
flowchart TD
    A["HR Policy PDF"] --> B["PDF Text Extraction - PyPDF"]
    B --> C["Text Chunking"]
    C --> D["Sentence Transformer Embeddings"]
    D --> E["FAISS Vector Index"]

    F["User Question"] --> G["Query Embedding"]
    G --> H["Similarity Search"]
    E --> H

    H --> I["Relevant Context Retrieval"]
    I --> J["Groq LLM"]
    J --> K["Generated Answer"]
    K --> L["Streamlit Interface"]
```



## 🎯 Problem Statement

Traditional HR policy documents contain large amounts of information, making manual searching difficult and inefficient.

This project aims to develop an intelligent document question-answering system that retrieves relevant information from HR PDFs and generates context-based responses.

## ✨ Key Features

- PDF document text extraction.
- Text chunking for efficient document processing.
- Semantic search using sentence embeddings.
- FAISS-based vector similarity search.
- Context retrieval from relevant document sections.
- AI-powered response generation using Groq.
- Natural language question answering.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core development |
| PyPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| NLP | Text processing |
| Groq API | AI-powered response generation |
| NumPy | Numerical operations |
| Python-dotenv | Environment configuration |

## 🏗️ System Architecture

The project follows a Retrieval-Augmented Generation (RAG) workflow.

1. **Document Loading:** Extracts text from HR policy PDF documents using PyPDF.
2. **Text Chunking:** Splits extracted text into smaller chunks for efficient processing.
3. **Embedding Generation:** Converts text chunks into numerical vector representations using Sentence Transformers.
4. **Vector Storage:** Stores and indexes embeddings using FAISS.
5. **Semantic Retrieval:** Converts user queries into embeddings and retrieves relevant document chunks.
6. **Response Generation:** Sends the retrieved context and user query to the Groq-powered language model to generate an answer.

## 🔄 RAG Workflow

User Query → Query Embedding → FAISS Similarity Search → Relevant Context Retrieval → Groq LLM → Generated Answer

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/tejazwini19/HR-Policy-Assistant-RAG.git
```

### 2. Navigate to the project directory

```bash
cd HR-Policy-Assistant-RAG
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project directory and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

Never upload your API key or `.env` file to GitHub.

### 7. Run the application

Use the appropriate Python command for your application entry-point file.

For example, if your main file is `app.py`:

```bash
python app.py
```
## Application Screenshot

![HR Policy Assistant](screenshots/hr-assistant.png)


## 💡 Example Use Cases

- Ask questions about employee leave policies.
- Retrieve information from HR policy documents.
- Search for relevant policy information using natural language.
- Reduce manual effort when navigating lengthy HR documents.

## 🚀 Future Enhancements

- Support for multiple HR policy documents.
- Improved answer accuracy and source references.
- Conversation history.
- Enhanced document retrieval and ranking.
- User-friendly web interface.

## 👩‍💻 Developer

**Tejazwini V.**

B.Tech – Computer Science and Business Systems

GitHub: [tejazwini19](https://github.com/tejazwini19)

---

*Developed as an AI-powered document question-answering project using Retrieval-Augmented Generation (RAG).* 