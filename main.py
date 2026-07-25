from pipeline import process_yt
from utils.chat import chat

process_yt("https://www.youtube.com/watch?v=LNHBMFCzznE")

while True:
    query = input("\nYou: ")

    if query.lower() in ["exit", "quit"]:
        break

    response = chat(query)

    print(f"\nAssistant: {response}\n")