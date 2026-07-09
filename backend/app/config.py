from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    APP_NAME = "AI-First CRM HCP Module"

    DATABASE_URL = os.getenv("DATABASE_URL")

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

settings = Settings()