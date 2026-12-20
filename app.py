
import streamlit as st

from rag_pipeline import (
    process_pdfs,
    retrieve_documents,
    generate_answer
)

st.set_page_config(
    page_title="HR PDF Assistant",
    page_icon="📄"
)

st.title("HR PDF Assistance Chatbot")

st.write(
    "Upload HR policy PDFs and ask questions."
)

if "index" not in st.session_state:
    st.session_state.index = None
    st.session_state.chunks = []
    st.session_state.metadata = []
    st.session_state.messages = []

# Upload PDF
uploaded_files = st.file_uploader(
    "Upload HR Policy PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

# Process PDF
if st.button("Process Documents"):

    if uploaded_files:

        try:
            with st.spinner("Processing PDFs..."):

                index, chunks, metadata = process_pdfs(
                    uploaded_files
                )

                st.session_state.index = index
                st.session_state.chunks = chunks
                st.session_state.metadata = metadata
                st.session_state.messages = []

            st.success("Documents processed successfully!")

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please upload a PDF.")

st.divider()

# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Ask question
question = st.chat_input("Ask about HR policies...")

if question:

    if st.session_state.index is None:

        st.warning("Please process your PDF first.")

    else:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Finding answers..."):

                try:
                    results = retrieve_documents(
                        question,
                        st.session_state.index,
                        st.session_state.chunks,
                        st.session_state.metadata
                    )

                    answer = generate_answer(
                        question,
                        results
                    )

                    st.markdown(answer)

                    with st.expander("View sources"):

                        for doc in results:
                            st.write(
                                f"{doc['source']} - "
                                f"Page {doc['page']}"
                            )

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Error: {e}")
