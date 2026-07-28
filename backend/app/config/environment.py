from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / ".env"

print("ENV FILE:", ENV_FILE)
print("EXISTS:", ENV_FILE.exists())

loaded = load_dotenv(ENV_FILE)

print("LOADED:", loaded)