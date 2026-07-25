from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def embed_text(text: str) -> list[float]:
    """
    Generate embedding for a single text.
    """
    return embeddings.embed_query(text)


def embed_chunks(chunks: list[str]) -> list[list[float]]:
    """
    Generate embeddings for multiple chunks.
    """
    return embeddings.embed_documents(chunks)
