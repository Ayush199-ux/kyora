from pathlib import Path
from dotenv import load_dotenv
import os

dotenv_path = Path(__file__).parent / ".env"

print("Path:", dotenv_path)
print("Exists:", dotenv_path.exists())

loaded = load_dotenv(dotenv_path)

print("Loaded:", loaded)
print("API Key:", repr(os.getenv("GROQ_API_KEY")))