import os

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS

KNOWLEDGE_BASE_PATH = os.environ.get("KNOWLEDGE_BASE_PATH", "data/knowledge_base.md")
VECTOR_DB_PATH = os.environ.get("VECTOR_DB_PATH", "data/vectorstore")


def load_documents():
    loader = TextLoader(KNOWLEDGE_BASE_PATH, encoding="utf-8")
    return loader.load()


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    return splitter.split_documents(documents)


def build_vectorstore(chunks):
    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(VECTOR_DB_PATH)


def main():
    print("Loading documents...")
    documents = load_documents()

    print("Splitting into chunks...")
    chunks = split_documents(documents)
    print(f"  {len(chunks)} chunks created")

    print("Generating embeddings and saving vectorstore...")
    build_vectorstore(chunks)
    print(f"  Vectorstore saved to '{VECTOR_DB_PATH}'")

    print("Ingestion complete.")


if __name__ == "__main__":
    main()
