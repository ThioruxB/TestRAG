from fastapi import APIRouter, UploadFile, File, HTTPException, BackgroundTasks
from typing import List
from app.services.llm import llm_service
from app.services.chunking import chunking_service
from app.services.vector_store import vector_store
from app.models.schemas import QueryRequest, QueryResponse, ChunkResponse
import json

router = APIRouter()

async def process_document(file_content: str, filename: str):
    print(f"Processing file: {filename}")
    try:
        # 1. Create Document
        doc_id = await vector_store.create_document(filename)
        print(f"Document created with ID: {doc_id}")
        
        # 2. Chunking
        print("Starting chunking...")
        chunks = chunking_service.chunk_markdown(file_content)
        print(f"Chunking complete. Generated {len(chunks)} chunks.")
        
        # 3. Embeddings & Storage
        chunks_data = []
        for i, chunk in enumerate(chunks):
            # Create text representation for embedding
            text_to_embed = chunk.get("content", "")
            if not text_to_embed:
                print(f"Skipping chunk {i}: No content")
                continue
                
            print(f"Generating embedding for chunk {i}...")
            embedding = llm_service.get_embedding(text_to_embed)
            
            chunks_data.append({
                "document_id": doc_id,
                "content": chunk, # Store the full JSON chunk
                "metadata": chunk.get("metadata", {}),
                "embedding": embedding
            })
        
        if chunks_data:
            print(f"Inserting {len(chunks_data)} chunks into Supabase...")
            await vector_store.add_chunks(chunks_data)
            print("Chunks inserted successfully.")
        else:
            print("No chunks to insert.")
            
    except Exception as e:
        print(f"ERROR in process_document: {e}")
        import traceback
        traceback.print_exc()

@router.post("/upload")
async def upload_document(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    print(f"Received upload request for: {file.filename}")
    if not file.filename.endswith(".md"):
        raise HTTPException(status_code=400, detail="Only Markdown files are allowed")
    
    content = await file.read()
    try:
        text_content = content.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="Invalid file encoding")
        
    # Process in background to avoid timeout
    background_tasks.add_task(process_document, text_content, file.filename)
    
    return {"message": "File uploaded and processing started", "filename": file.filename}

@router.post("/query", response_model=QueryResponse)
async def query_document(request: QueryRequest):
    print(f"Received query: {request.question}")
    try:
        # 1. Generate Query Embedding
        print("Generating query embedding...")
        query_embedding = llm_service.get_query_embedding(request.question)
        
        # 2. Search Similar Chunks
        print("Searching similar chunks...")
        similar_chunks = await vector_store.search_similar_chunks(query_embedding)
        print(f"Found {len(similar_chunks)} similar chunks.")
        
        # 3. Construct Context
        context_text = ""
        for chunk in similar_chunks:
            content_json = chunk.get("content", {})
            text = content_json.get('content', '')
            meta = content_json.get('metadata', {})
            context_text += f"- {text} (Metadata: {meta})\n"
        
        # 4. Generate Answer
        print("Generating LLM response...")
        prompt = f"""
        You are a helpful assistant. Answer the user's question based ONLY on the following context.
        
        Context:
        {context_text}
        
        Question: {request.question}
        
        Answer:
        """
        
        answer = llm_service.generate_response(prompt)
        print("Response generated.")
        
        return QueryResponse(answer=answer, context=similar_chunks)
    except Exception as e:
        print(f"ERROR in query_document: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/chunks", response_model=List[ChunkResponse])
async def get_chunks():
    chunks = await vector_store.get_all_chunks()
    return chunks

@router.delete("/documents/{id}")
async def delete_document(id: int):
    await vector_store.delete_document(id)
    return {"message": "Document deleted"}
