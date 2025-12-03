import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv("backend/.env")

API_KEY = os.getenv("GEMINI_API_KEY")
print(f"API Key loaded: {API_KEY[:20]}..." if API_KEY else "No API Key found!")

genai.configure(api_key=API_KEY)

# Test 1: Simple text generation
print("\n=== Test 1: Simple Generation ===")
try:
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content("Say hello in one word")
    print(f"Success: {response.text}")
except Exception as e:
    print(f"Error: {e}")

# Test 2: JSON generation
print("\n=== Test 2: JSON Generation ===")
try:
    model = genai.GenerativeModel('gemini-1.5-flash', generation_config={"response_mime_type": "application/json"})
    response = model.generate_content('Return a JSON array with one object: {"name": "test", "value": 123}')
    print(f"Success: {response.text}")
except Exception as e:
    print(f"Error: {e}")

# Test 3: Embedding
print("\n=== Test 3: Embedding ===")
try:
    result = genai.embed_content(
        model="models/text-embedding-004",
        content="Hello world",
        task_type="retrieval_document"
    )
    print(f"Success: Generated embedding with {len(result['embedding'])} dimensions")
except Exception as e:
    print(f"Error: {e}")
