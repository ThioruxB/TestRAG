import sys
import os

# Set environment before importing
os.environ['GEMINI_API_KEY'] = 'AIzaSyAeLQ790hbdcL1dws7TV-snOx8jHuIZ2dI'

sys.path.insert(0, 'backend')

# Now import
import google.generativeai as genai

genai.configure(api_key=os.environ['GEMINI_API_KEY'])

# Test chunking prompt
test_content = """# Test Document

This is a simple test document for the RAG system.

## Section 1

In 2024, the company achieved revenue of $1,500,000 in the Technology category.

## Section 2

The Q4 results showed a growth of 25% compared to the previous quarter."""

prompt = f"""
You are a specialized document parser. Your task is to split the following Markdown text into semantic chunks.

STRICT OUTPUT FORMAT:
You must return a JSON Array. Each item in the array must be an object with these exact keys:
- "content": (string) The actual text content of the chunk. Keep it between 200-400 tokens if possible.
- "metadata": (object) A dictionary of ANY relevant metadata you can extract from the context (e.g., "year", "category", "author", "title", "date", "section"). If no metadata is found, return an empty object.

RULES:
1. Do not break semantic context.
2. Detect tables and lists and keep them together if they are small.
3. Return ONLY the JSON array. No markdown formatting like ```json ... ```.

MARKDOWN CONTENT:
{test_content}

IMPORTANT: Return ONLY valid JSON. No explanations, no markdown formatting.
"""

print("=== Testing Gemini JSON Generation ===")
try:
    model = genai.GenerativeModel('models/gemini-2.5-flash-latest')
    response = model.generate_content(prompt)
    print(f"Success! Response:\n{response.text}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
