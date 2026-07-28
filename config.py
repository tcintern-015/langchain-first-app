import os
from dotenv import load_dotenv

# Loads variables from a .env file into the environment (if present)
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
CHAT_MODEL = os.getenv("CHAT_MODEL", "gpt-4o-mini")

if not OPENAI_API_KEY:
    print(
        "WARNING: OPENAI_API_KEY is not set. Copy .env.example to .env and add your key "
        "before running the app."
    )
