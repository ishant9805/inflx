import os

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

_VECTOR_DB_PATH = os.environ.get("VECTOR_DB_PATH", "data/vectorstore")
_TOP_K = int(os.environ.get("RETRIEVER_TOP_K", "4"))

_embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
_vectorstore = FAISS.load_local(
    _VECTOR_DB_PATH,
    _embeddings,
    allow_dangerous_deserialization=True,
)


def retrieve_context(query: str) -> str:
    docs = _vectorstore.similarity_search(query, k=_TOP_K)
    return "\n\n".join(doc.page_content for doc in docs)
