# This is a proper terminal chat implementation using Google GenAI's chat capabilities. The chat will only stop when the user decides to end it when the word "exit" is typed.

from dotenv import load_dotenv
from google import genai


def main():
    
    load_dotenv()


    model = "gemini-2.5-flash"
    query = input("Ask your question: ")

    client = genai.Client()

    chat = client.chats.create(model=model)

    is_exit = False
    while is_exit != True:
        response = chat.send_message(query)
        if "exit" in query.lower():
            print("**********************")
            print("Exiting chat. Goodbye!")
            is_exit = True
        else:
            print(response.text)
            query = input("Ask your next question: ")
 


if __name__ == "__main__":
    main()
    