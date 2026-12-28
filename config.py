
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Groq API configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Model configuration
MODEL_NAME = "openai/gpt-oss-20b"

# Agent configuration
MAX_TOOL_CALLS = 10
MAX_TOKENS = 2048
TEMPERATURE = 0.2

# Project configuration
PROJECT_NAME = "Groq Research Assistant"
