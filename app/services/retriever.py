import os

from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings

_VECTOR_DB_PATH = os.environ.get("VECTOR_DB_PATH", "data/vectorstore")
_TOP_K = int(os.environ.get("RETRIEVER_TOP_K", "2"))

_embeddings = None
_vectorstore = None


def _get_embeddings():
    global _embeddings
    if _embeddings is None:
        _embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
    return _embeddings


def reset_embeddings():
    global _embeddings, _vectorstore
    _embeddings = None
    _vectorstore = None


def _load_vectorstore():
    global _vectorstore
    if _vectorstore is None:
        if not os.path.exists(os.path.join(_VECTOR_DB_PATH, "index.faiss")):
            return None
        _vectorstore = FAISS.load_local(
            _VECTOR_DB_PATH,
            _get_embeddings(),
            allow_dangerous_deserialization=True,
        )
    return _vectorstore


def retrieve_context(query: str) -> str:
    store = _load_vectorstore()
    if store is None:
        return ""
    docs = store.similarity_search(query, k=_TOP_K)
    return "\n\n".join(doc.page_content for doc in docs)
