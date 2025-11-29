from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    load_dotenv()

    client = genai.Client()


    model = "gemini-2.5-flash"

    response = client.models.generate_content(
    model=model,
    contents=types.Content(
        parts=[
            types.Part(
                file_data=types.FileData(file_uri='https://www.youtube.com/watch?v=YhvLXwmCO4E')
            ),
            types.Part(text='prepare a Summarised transcript of this video which can be used as a context for a chat related to this video.')
        ]
    )
)
    chat_context = (f"{response.text}")

    # Start chat session
    chat = client.chats.create(model=model)

    # Send first message (text-only)
    initial_message = (
        f"Here is a video context: {chat_context}\n"
        "Analyse it and i will ask questions about the video."
    )

    # First turn
    initial_response = chat.send_message(initial_message)
    print("Assistant:", initial_response.text)

    # Multi-turn chatting
    while True:
        query = input("You (type 'exit' to quit): ").strip()
        if query.lower() == "exit":
            print("Exiting chat.")
            break

        response = chat.send_message(query)
        print("Assistant:", response.text)


if __name__ == "__main__":
    main()
