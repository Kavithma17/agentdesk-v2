"""Sprint 1, task 5: a terminal chat with Gemini.

Part B: with memory. We keep the whole conversation in a list and send it every time,
because Gemini itself remembers nothing between calls.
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

# The conversation so far. Each item is one message, tagged with who said it.
history = []

print("Lanka Threads support bot. Type 'q' to quit.")

while True:
    question = input("\nYou: ").strip()

    if question == "q":
        break
    if question == "":
        continue  # ignore empty Enter presses

    # 1. Add the customer's message to the history.
    history.append(types.Content(role="user", parts=[types.Part(text=question)]))

    # 2. Send the WHOLE history, not just the new question.
    response = client.models.generate_content(
        model=MODEL,
        contents=history,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )
    answer = response.text
    print("Bot:", answer)

    # 3. Add the bot's reply too, so the next call includes it.
    history.append(types.Content(role="model", parts=[types.Part(text=answer)]))
