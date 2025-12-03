from pydantic import BaseModel
from typing import List, Optional, Any

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    answer: str
    context: List[Any]

class ChunkResponse(BaseModel):
    id: int
    document_id: int
    content: Any
    metadata: Optional[Any] = None
