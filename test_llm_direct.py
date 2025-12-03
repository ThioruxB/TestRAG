import sys
sys.path.insert(0, 'backend')

from app.services.llm import llm_service

print("=== Direct LLM Test ===")
try:
    print("Step 1: Calling _ensure_configured...")
    llm_service._ensure_configured()
    print("Step 2: Configuration successful!")
    
    print("Step 3: Testing generate_content directly...")
    response = llm_service._chat_model.generate_content("Say hello")
    print(f"Step 4: Success! Response: {response.text}")
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
