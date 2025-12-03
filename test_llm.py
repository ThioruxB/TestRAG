import sys
sys.path.insert(0, 'backend')

from app.services.llm import llm_service

test_prompt = """
You are a specialized document parser. Your task is to split the following Markdown text into semantic chunks.

STRICT OUTPUT FORMAT:
You must return a JSON Array. Each item in the array must be an object with these exact keys:
- "content": (string) The actual text content of the chunk.
- "metadata": (object) A dictionary of ANY relevant metadata.

MARKDOWN CONTENT:
# Test
This is a test document from 2024.
"""

print("=== Testing LLM Service ===")
try:
    print("Calling generate_json...")
    response = llm_service.generate_json(test_prompt)
    print(f"Success! Response: {response}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
