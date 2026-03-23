import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "AI Persona API"
    GROQ_API_KEY: str = os.getenv("OPENROUTER_API_KEY")
    MODEL_NAME: str = "qwen/qwen3-235b-a22b-2507"

settings = Settings()