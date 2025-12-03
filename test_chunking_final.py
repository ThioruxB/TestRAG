import sys
import os
os.environ['GEMINI_API_KEY'] = 'AIzaSyAeLQ790hbdcL1dws7TV-snOx8jHuIZ2dI'
sys.path.insert(0, 'backend')

import google.generativeai as genai
import json

genai.configure(api_key=os.environ['GEMINI_API_KEY'])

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
- "content": (string) The actual text content of the chunk.
- "metadata": (object) A dictionary of ANY relevant metadata.

RULES:
1. Do not break semantic context.
2. Return ONLY the JSON array. No markdown formatting.

MARKDOWN CONTENT:
{test_content}

IMPORTANT: Return ONLY valid JSON. No explanations, no markdown formatting.
"""

print("=== Testing Chunking with Correct Model ===")
try:
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    response = model.generate_content(prompt)
    print(f"Raw response:\n{response.text}\n")
    
    # Try to parse
    cleaned = response.text.replace("```json", "").replace("```", "").strip()
    chunks = json.loads(cleaned)
    print(f"Success! Generated {len(chunks)} chunks:")
    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i+1}:")
        print(f"  Content: {chunk.get('content', '')[:100]}...")
        print(f"  Metadata: {chunk.get('metadata', {})}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
