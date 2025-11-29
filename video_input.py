from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    # Step 2 - Load environment variables from .env file
    load_dotenv()

    # Step 3 - Set up the API key for GenAI
    model = "gemini-2.5-flash"

    client = genai.Client()

    response = client.models.generate_content(
    model=model,
    contents=types.Content(
        parts=[
            types.Part(
                file_data=types.FileData(file_uri='https://www.youtube.com/watch?v=YhvLXwmCO4E')
            ),
            types.Part(text='Please summarize the video in 3 sentences.')
        ]
    )
)
    print(response.text)


if __name__ == "__main__":
    main()
    