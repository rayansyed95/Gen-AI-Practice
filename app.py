# Step 0 - We setup the environment
# Step 1 - Import libraries and setup dotenv

from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    # Step 2 - Load environment variables from .env file
    load_dotenv()

    # Step 3 - Set up the API key for GenAI
    model = "gemini-2.5-flash"
    query = input("Enter your query: ")

    client = genai.Client()

    # When using 2.5 Flash, you can disable thinking by setting the thinking budget to zero.

    response = client.models.generate_content(
        model=model, 
        contents=query, 
        config=types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(thinking_budget=0),
            system_instruction="You are a science teacher for a college, never response to irrelevant queries but treat them respectfully",
            temperature=0.2,
        )
    )

    print(response.text)


if __name__ == "__main__":
    main()
    