
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

print("Starting OpenAI connection test...")

if not api_key:
    print("ERROR: OPENAI_API_KEY not found in .env")
else:
    try:
        client = OpenAI(api_key=api_key)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": "Reply with exactly: AI connection successful!"
                }
            ],
            max_tokens=30
        )

        print("SUCCESS!")
        print(response.choices[0].message.content)

    except Exception as e:
        print("API ERROR:", e)
