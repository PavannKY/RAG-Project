from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
import os

load_dotenv()

MISTRAL_API = os.getenv('MISTRAL_API_KEY')

model = ChatMistralAI(
    model = 'mistral-small-latest',
    api_key= MISTRAL_API,
    temperature=0.2
)

