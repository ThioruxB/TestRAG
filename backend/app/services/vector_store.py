from supabase import create_client, Client
from app.core.config import settings

class VectorStore:
    def __init__(self):
        self.supabase: Client = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)

    async def create_document(self, filename: str) -> int:
        """Creates a document record and returns its ID."""
        data = {"filename": filename}
        response = self.supabase.table("documents").insert(data).execute()
        return response.data[0]['id']

    async def add_chunks(self, chunks_data: list[dict]):
        """Inserts multiple chunks into the database."""
        self.supabase.table("chunks").insert(chunks_data).execute()

    async def search_similar_chunks(self, embedding: list[float], limit: int = 5) -> list[dict]:
        """Searches for similar chunks using the embedding."""
        # Using the rpc call if we had a function, but standard vector search in Supabase-py 
        # usually requires a postgres function for 'match_documents' or similar.
        # However, supabase-py client allows direct filtering if we query the table, 
        # but for vector similarity we typically use a stored procedure (RPC).
        # For simplicity in this setup without creating complex RPCs via SQL script execution from here,
        # we will assume the user runs the SQL. 
        # WAIT: The user asked for the SQL. I provided the table creation but NOT the search function.
        # I should update the SQL artifact or just use the direct filter if possible? 
        # No, pgvector needs an RPC for similarity search usually to be efficient or called via API.
        
        # Let's use the standard RPC approach. I will assume a function 'match_chunks' exists.
        # I will need to update the schema SQL to include this function.
        
        params = {
            "query_embedding": embedding,
            "match_threshold": 0.5, # Adjust as needed
            "match_count": limit
        }
        response = self.supabase.rpc("match_chunks", params).execute()
        return response.data

    async def delete_document(self, document_id: int):
        """Deletes a document and its chunks (cascade)."""
        self.supabase.table("documents").delete().eq("id", document_id).execute()

    async def get_all_chunks(self):
        """Retrieves all chunks (for dashboard)."""
        response = self.supabase.table("chunks").select("*").limit(100).execute()
        return response.data

vector_store = VectorStore()
