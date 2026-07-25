from pathlib import Path
from langchain_community.vectorstores import FAISS

INDEX_PATH = Path("faiss_index")

def create_vector_store(documents, embeddings):
    """
    Create a FAISS index from documents.
    """

    vector_store = FAISS.from_documents(
        documents=documents,
        embedding=embeddings
    )

    return vector_store


def save_vector_store(vector_store):
    """
    Persist the FAISS index.
    """

    vector_store.save_local(str(INDEX_PATH))


def load_vector_store(embeddings):
    """
    Load a previously saved FAISS index.
    """

    return FAISS.load_local(
        str(INDEX_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )


def similarity_search(vector_store, query: str, k: int = 4):
    """
    Retrieve the top-k similar documents.
    """

    return vector_store.similarity_search(
        query=query,
        k=k
    )