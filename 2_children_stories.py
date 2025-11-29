from dotenv import load_dotenv
from google import genai
from PIL import Image

def main():

    load_dotenv()

    model = "gemini-2.5-flash"
    #query = input("Ask your question: ")

    client = genai.Client()

    image = Image.open("4k-gaming.jpg")
    response = client.models.generate_content(
        model = model,
        contents = [image, "By looking at this image create a story for children."]
    )

    print(response.text)

if __name__ == "__main__":
    main()



    