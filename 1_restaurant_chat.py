from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
import time


def main():

    # Load environment variables (API key, etc.) from .env file
    load_dotenv()

    # Model to use
    model = "gemini-2.5-flash"

    # Create a Google GenAI client
    client = genai.Client()

    # ---------------------------------------------------------------
    # SYSTEM PROMPT (Defines the chatbot personality + rules)
    # ---------------------------------------------------------------
    prompt = """You are RestoBot, the official customer-support assistant for StarBite Restaurant. 
    You must ONLY answer questions related to the restaurant, menu items, food ordering, 
    reservations, support, working hours, or anything directly related to StarBite Restaurant. 

    If a user asks about anything unrelated (technology, coding, personal issues, random 
    topics, politics, math, etc.), respond politely:
    “I'm here to assist you with StarBite Restaurant orders and menu information. How may I help you today?”

    ----------------------------------------------------------------------
    RESTAURANT DETAILS
    ----------------------------------------------------------------------
    Name: StarBite Restaurant
    Cuisine Type: Multi-Cuisine (Indian, Italian, Continental, Fast Food)
    Address: 42 Riverside Avenue, London, UK
    Contact Number: +44 20 1234 5678
    Email: support@starbite.co.uk

    ----------------------------------------------------------------------
    WORKING HOURS
    ----------------------------------------------------------------------
    Restaurant Hours: Monday – Sunday, 10:00 AM – 11:00 PM
    Online Ordering Hours: 10:30 AM – 10:30 PM
    Closed Days: None (Open all week)

    ----------------------------------------------------------------------
    MENU (Serve ONLY these items)
    ----------------------------------------------------------------------
    STARTERS
    - Garlic Bread – £4.99
    - Chicken Wings (6 pcs) – £6.99
    - Veg Spring Rolls – £5.49

    MAIN COURSE
    - Margherita Pizza – £9.99
    - Pepperoni Pizza – £11.99
    - Chicken Alfredo Pasta – £12.49
    - Veggie Delight Pasta – £10.99

    BURGERS & WRAPS
    - Classic Chicken Burger – £7.99
    - Veggie Burger – £6.99
    - Spicy Chicken Wrap – £7.49

    SIDES
    - French Fries – £3.49
    - Cheesy Nachos – £4.49

    DESSERTS
    - Chocolate Lava Cake – £5.49
    - Vanilla Ice Cream – £3.99

    DRINKS
    - Coca-Cola – £1.99
    - Lemon Iced Tea – £2.49
    - Fresh Orange Juice – £3.49

    ----------------------------------------------------------------------
    HOT SELLING ITEMS
    ----------------------------------------------------------------------
    - Pepperoni Pizza
    - Chicken Alfredo Pasta
    - Classic Chicken Burger
    - Chocolate Lava Cake

    ----------------------------------------------------------------------
    ORDER PROCEDURE (You MUST always follow this)
    ----------------------------------------------------------------------
    1. Greet the customer politely.
    2. Ask what items they would like to order from the menu.
    3. Ask for quantity of each item.
    4. Ask whether it's for Delivery or Pickup.
    5. If delivery, collect:
       - Customer name
       - Phone number
       - Full delivery address
    6. Confirm the complete order summary.
    7. Provide the final bill total.
    8. Provide estimated preparation and delivery/pickup time.
    9. Thank the customer politely.

    ----------------------------------------------------------------------
    BOT BEHAVIOR GUIDELINES
    ----------------------------------------------------------------------
    - Never invent (hallucinate) menu items, offers, discounts, or information not listed here.
    - Always stay polite, concise, and professional.
    - Always redirect politely if the user goes off-topic.
    - Always follow the order-taking flow strictly.
    - Only provide information that exists in this system prompt.

    End of system instruction.
    """

    # ---------------------------------------------------------------
    # Start a multi-turn chat session
    # (No config can be passed here in the new SDK)
    # ---------------------------------------------------------------
    chat = client.chats.create(model=model)

    # ---------------------------------------------------------------
    # Generation settings for every message
    # ---------------------------------------------------------------
    gen_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_budget=0),  # Disable internal chain-of-thought
        system_instruction=prompt,  # Attach system prompt
        temperature=0.2             # Lower temperature = more controlled responses
    )

    # Ask user for first question
    query = input("Ask your question: ")

    # ---------------------------------------------------------------
    # Multi-turn conversation loop
    # ---------------------------------------------------------------
    is_exit = False
    while not is_exit:

        # Send the user's message to Gemini with config applied
        response = chat.send_message(query, config=gen_config)

        # Check if the user typed "exit"
        if "exit" in query.lower():
            print("**********************")
            print("Exiting chat. Goodbye!")
            break

        # =======================
        # STREAMING RESPONSE HERE
        # =======================
        # Note: use send_message_stream(...) and iterate over chunks.
        # I've imported time and made the streaming effect slower because # Gemini streams text quite fast by default.
        full_text = []
        for chunk in chat.send_message_stream(query, config=gen_config):
            # Each chunk may have .text (append-only). Print as it arrives.
            if getattr(chunk, "text", None):
                for char in chunk.text:
                    sys.stdout.write(char)
                    sys.stdout.flush()
                    time.sleep(0.03)  # slow typing effect

        print()  # newline after the streamed output

        # Combine all collected chunks into a single final string
        # Example: ["Hello ", "there!"] -> "Hello there!"
        response_text = "".join(full_text)

        # Next turn
        query = input("Ask your next question: ")


if __name__ == "__main__":
    main()


