from dotenv import load_dotenv
from google import genai


def main():
    # Step 2 - Load environment variables from .env file
    load_dotenv()

    # Step 3 - Set up the API key for GenAI
    model = "gemini-2.5-flash"
    query = input("Enter your query: ")

    client = genai.Client()

    # When using 2.5 Flash, you can disable thinking by setting the thinking budget to zero.

    chat = client.chats.create(model=model)

    response = chat.send_message("I have 2 dogs in my house.")
    print(response.text)

    response = chat.send_message("How many paws are in my house?")
    print(response.text)

    for message in chat.get_history():
        print(f'role - {message.role}',end=": ")
        print(message.parts[0].text)


if __name__ == "__main__":
    main()
    