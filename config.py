"""Configuration for the Trade Agent."""
import os
from dotenv import load_dotenv

load_dotenv()  # looks for .env in current directory


# Gemini API Key - set via environment variable
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Model configuration
GEMINI_MODEL = "gemini-2.5-flash"

# Data paths
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
TRADES_FILE = os.path.join(DATA_DIR, "trades.csv")
