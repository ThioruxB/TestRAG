import json
from app.services.llm import llm_service

class ChunkingService:
    def chunk_markdown(self, content: str) -> list[dict]:
        """
        Uses Gemini to intelligently chunk the markdown content into structured JSON.
        """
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
        {content}
        """
        
        try:
            response_text = llm_service.generate_json(prompt)
            print(f"DEBUG: Raw Gemini response: {response_text}") # Debug print
            
            # Clean up if the model adds markdown code blocks despite instructions
            cleaned_text = response_text.replace("```json", "").replace("```", "").strip()
            chunks = json.loads(cleaned_text)
            return chunks
        except Exception as e:
            print(f"Error during chunking: {e}")
            print(f"Failed text was: {response_text if 'response_text' in locals() else 'No response'}")
            # Fallback: return one big chunk or handle error
            return [{
                "content": content[:1000], # Truncate fallback
                "metadata": {"error": "Chunking failed, raw content returned"}
            }]

chunking_service = ChunkingService()
