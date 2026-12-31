print("hello python ")

# chatbort

import os
from google import genai
from dotenv import load_dotenv

load_dotenv()


apikeys=os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=apikeys)

while True:

    user_input = input("you:-")

    if user_input.lower() == "exit":
        break
    
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_input
    )

    print("Answer:-" , response.text)
