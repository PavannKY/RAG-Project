from langchain_core.prompts import PromptTemplate
from utils.vector_store import load_vector_store,similarity_search
from utils.embedding import embeddings
from utils.llm import model

prompt = PromptTemplate(
    template="""
    You are a helpful assistant that answer questions based on the video transcript.

    Answer the question only using the context below.
    if the context is not enough to answer the question do not make any assumtions just say "I don't know"

    context:
    {context}

    question:
    {question}
""",

    input_variables={'context','question'}
)

def chat(query: str):
    vector_db = load_vector_store(embeddings)

    docs = similarity_search(vector_store=vector_db,query=query,k=3)

    context = "\n\n".join(doc.page_content for doc in docs)

    chain = prompt | model

    response = chain.invoke({
        "context" : context,
        "question" : query 
    })

    return response.content