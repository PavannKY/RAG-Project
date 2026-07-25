import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def transcribe_audio(audio_path: str) -> dict:
    """
    Transcribe an audio file using Groq Whisper.
    """

    with open(audio_path, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            file=audio_file,
            model="whisper-large-v3-turbo",
            response_format="verbose_json",
        )

    transcript = []
    full_text = []

    for segment in transcription.segments:
        transcript.append(
            {
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"].strip(),
            }
        )

        full_text.append(segment["text"].strip())

    return {
        "language": transcription.language,
        "duration": transcription.duration,
        "text": " ".join(full_text),
        "segments": transcript,
    }