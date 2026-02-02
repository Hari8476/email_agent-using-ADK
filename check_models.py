import sys
import os
from dotenv import load_dotenv
from google import genai

# Redirect stdout to file
sys.stdout = open('models_log.txt', 'w')
sys.stderr = sys.stdout

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("No API key found.")
else:
    client = genai.Client(api_key=api_key)
    try:
        # Paging through models to find gemini ones
        print("Listing models...")
        count = 0
        for m in client.models.list():
            print(f" - {m.name}")
            count += 1
        print(f"Total models found: {count}")
    except Exception as e:
        print(f"Error listing models: {e}")

sys.stdout.close()
