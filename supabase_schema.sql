-- Enable the pgvector extension to work with embedding vectors
create extension if not exists vector;

-- Create a table to store uploaded documents
create table documents (
  id bigint primary key generated always as identity,
  filename text not null,
  upload_date timestamp with time zone default timezone('utc'::text, now()) not null
);

-- Create a table to store chunks
create table chunks (
  id bigint primary key generated always as identity,
  document_id bigint references documents(id) on delete cascade,
  content jsonb not null, -- Storing the structured JSON content
  metadata jsonb, -- Additional metadata if needed
  embedding vector(768) -- Gemini text-embedding-004 dimension
);

-- Create an index for faster similarity search
create index on chunks using hnsw (embedding vector_cosine_ops);

-- Function to search for similar chunks
create or replace function match_chunks (
  query_embedding vector(768),
  match_threshold float,
  match_count int
)
returns table (
  id bigint,
  content jsonb,
  metadata jsonb,
  similarity float
)
language plpgsql
as $$
begin
  return query
  select
    chunks.id,
    chunks.content,
    chunks.metadata,
    1 - (chunks.embedding <=> query_embedding) as similarity
  from chunks
  where 1 - (chunks.embedding <=> query_embedding) > match_threshold
  order by chunks.embedding <=> query_embedding
  limit match_count;
end;
$$;
