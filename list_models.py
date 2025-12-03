import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv("backend/.env")

API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

print("=== Available Models ===")
for model in genai.list_models():
    if 'generateContent' in model.supported_generation_methods:
        print(f"- {model.name}")
