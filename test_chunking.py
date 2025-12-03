import sys
sys.path.insert(0, 'backend')

from app.services.chunking import chunking_service

# Read test file
with open('test_document.md', 'r', encoding='utf-8') as f:
    content = f.read()

print("=== Testing Chunking Service ===")
print(f"Content length: {len(content)} characters\n")

try:
    chunks = chunking_service.chunk_markdown(content)
    print(f"\nSuccess! Generated {len(chunks)} chunks:")
    for i, chunk in enumerate(chunks):
        print(f"\n--- Chunk {i+1} ---")
        print(f"Content: {chunk.get('content', '')[:100]}...")
        print(f"Metadata: {chunk.get('metadata', {})}")
except Exception as e:
    print(f"\nError: {e}")
    import traceback
    traceback.print_exc()
