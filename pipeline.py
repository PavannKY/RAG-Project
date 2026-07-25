from utils.video_processing import validate_url,get_video_metadata,download_audio 
from utils.whisper import transcribe_audio
from utils.chunking import splitter,create_documents
from utils.embedding import embeddings
from utils.vector_store import create_vector_store,load_vector_store,save_vector_store,similarity_search

def process_yt(url:str):

    metadata = get_video_metadata(url)

    audio_path = download_audio(url)

    transcript = transcribe_audio(audio_path['file_path'])

    chunks = splitter.split_text(transcript['text'])

    documents = create_documents(
        chunks=chunks,
        metadata=metadata
    )

    vectorDB = create_vector_store(
        documents=documents,
        embeddings=embeddings
    )

    save_vector_store(vectorDB)

if __name__ == "__main__":
    process_yt('https://youtu.be/UF8uR6Z6KLc?si=Q4Lx9E8c55beR4N6')