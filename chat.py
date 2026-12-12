"""Sprint 1, task 5: a terminal chat with Gemini.

Part A: no memory yet. Every message is sent on its own.
"""

import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = os.getenv("LLM_MODEL", "gemini-3.5-flash")

# The system prompt: hidden instructions that give the bot its role.
SYSTEM_PROMPT = (
    "You are a friendly customer-support assistant for Lanka Threads, "
    "an online clothing shop in Sri Lanka. Keep replies short."
)

print("Lanka Threads support bot. Type 'q' to quit.")

while True:
    question = input("\nYou: ")

    if question == "q":
        break

    response = client.models.generate_content(
        model=MODEL,
        contents=question,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )
    print("Bot:", response.text)
