import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv("backend/.env")

API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

# Get first available model
models = [m for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
if models:
    model_name = models[0].name
    print(f"Using model: {model_name}")
    
    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content("Say hello in one word")
        print(f"Success! Response: {response.text}")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
else:
    print("No models available!")
