"""
smart-autobot / config.py
Central configuration — load from environment variables or .env file.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# WhatsApp Business API
WA_TOKEN       = os.getenv("WA_TOKEN", "")
WA_PHONE_ID    = os.getenv("WA_PHONE_ID", "")
WA_VERIFY_TOKEN = os.getenv("WA_VERIFY_TOKEN", "my_verify_token")

# OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# App
APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
APP_PORT = int(os.getenv("APP_PORT", 8000))
DEBUG    = os.getenv("DEBUG", "true").lower() == "true"
