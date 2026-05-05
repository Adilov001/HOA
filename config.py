from dotenv import load_dotenv
import os

load_dotenv()  # This looks for the .env file in your project root

# Fetching variables with a fallback check
BOT_TOKEN = os.getenv("BOT_TOKEN")
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

# Quick debug check (Optional: remove this once it works)
if not BOT_TOKEN:
    print("❌ ERROR: BOT_TOKEN not found in .env file!")