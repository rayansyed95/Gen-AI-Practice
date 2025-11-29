from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    # Step 2 - Load environment variables from .env file
    load_dotenv()

    # Step 3 - Set up the API key for GenAI
    model = "gemini-2.5-flash"

    client = genai.Client()

    prompt = "Describe this audio clip"

    myfile = client.files.upload(file="audio.mp3")

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=[prompt, myfile]
    )

    print(response.text)


if __name__ == "__main__":
    main()

