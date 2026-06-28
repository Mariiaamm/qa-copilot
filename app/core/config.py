import os
from dotenv import load_dotenv

load_dotenv()

class Settings: 
    AI_PROVIDER = os.getenv("AI_PROVIDER", "mock")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

settings = Settings()