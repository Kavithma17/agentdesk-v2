"""Sprint 1, task 4: the first Gemini call. Proves the setup and API key work."""

import os

from dotenv import load_dotenv
from google import genai

# 1. Read .env so GEMINI_API_KEY is available (the key never appears in the code).
load_dotenv()

# 2. Create the client: our connection to Gemini.
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# 3. Send a message and wait for the reply.
response = client.models.generate_content(
    model=os.getenv("LLM_MODEL", "gemini-3.5-flash"),
    contents="Say hello to a customer of Lanka Threads, an online clothing shop in Sri Lanka. One sentence.",
)

# 4. Print the reply text.
print(response.text)
