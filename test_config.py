import sys
sys.path.insert(0, 'backend')

from app.core.config import settings

print("=== Configuration Check ===")
print(f"SUPABASE_URL: {settings.SUPABASE_URL}")
print(f"SUPABASE_KEY: {settings.SUPABASE_KEY[:20]}..." if settings.SUPABASE_KEY else "NOT SET")
print(f"GEMINI_API_KEY: {settings.GEMINI_API_KEY[:20]}..." if settings.GEMINI_API_KEY else "NOT SET")
