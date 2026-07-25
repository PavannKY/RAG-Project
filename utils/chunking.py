from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

# chunks = splitter.split_text(transcript)



def create_documents(chunks: list[str], metadata: dict) -> list[Document]:
    """
    Convert text chunks into LangChain Document objects.

    Args:
        chunks: List of text ch unks.
        metadata: Metadata associated with the source document.

    Returns:
        List of LangChain Document objects.
    """

    documents = []

    for index, chunk in enumerate(chunks):
        document = Document(
            page_content=chunk,
            metadata={
                **metadata,
                "chunk_id": index,
            },
        )
        documents.append(document)

    return documents