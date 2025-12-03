import google.generativeai as genai
from app.core.config import settings

class GeminiService:
    def __init__(self):
        self.embedding_model = "models/text-embedding-004"
        self._chat_model = None
        self._configured = False
    
    def _ensure_configured(self):
        """Ensure Gemini is configured with API key."""
        if not self._configured:
            print(f"Configuring Gemini with API key: {settings.GEMINI_API_KEY[:20]}..." if settings.GEMINI_API_KEY else "NO API KEY!")
            genai.configure(api_key=settings.GEMINI_API_KEY)
            # Use the exact model name that works
            self._chat_model = genai.GenerativeModel('models/gemini-2.5-flash')
            self._configured = True

    def get_embedding(self, text: str) -> list[float]:
        """Generates embedding for a given text."""
        self._ensure_configured()
        result = genai.embed_content(
            model=self.embedding_model,
            content=text,
            task_type="retrieval_document"
        )
        return result['embedding']

    def get_query_embedding(self, text: str) -> list[float]:
        """Generates embedding for a query."""
        self._ensure_configured()
        result = genai.embed_content(
            model=self.embedding_model,
            content=text,
            task_type="retrieval_query"
        )
        return result['embedding']

    def generate_response(self, prompt: str) -> str:
        """Generates a response from the LLM."""
        self._ensure_configured()
        response = self._chat_model.generate_content(prompt)
        return response.text

    def generate_json(self, prompt: str) -> str:
        """Generates a JSON response (useful for chunking)."""
        self._ensure_configured()
        try:
            # Use prompt engineering for JSON output
            json_prompt = f"{prompt}\n\nIMPORTANT: Return ONLY valid JSON. No explanations, no markdown formatting."
            response = self._chat_model.generate_content(json_prompt)
            return response.text
        except Exception as e:
            print(f"Error in generate_json: {e}")
            import traceback
            traceback.print_exc()
            raise e

llm_service = GeminiService()
