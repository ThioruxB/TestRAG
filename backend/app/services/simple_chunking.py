import json
import re

class SimpleChunkingService:
    def chunk_markdown(self, content: str, chunk_size: int = 500) -> list[dict]:
        """
        Simple chunking based on paragraphs and headings without LLM.
        """
        chunks = []
        
        # Split by double newlines (paragraphs)
        sections = content.split('\n\n')
        
        current_chunk = ""
        current_metadata = {"section": "Introduction"}
        
        for section in sections:
            section = section.strip()
            if not section:
                continue
            
            # Check if it's a heading
            if section.startswith('#'):
                # Save previous chunk if exists
                if current_chunk:
                    chunks.append({
                        "content": current_chunk.strip(),
                        "metadata": current_metadata.copy()
                    })
                    current_chunk = ""
                
                # Extract heading as new section
                heading_text = re.sub(r'^#+\s*', '', section)
                current_metadata = {"section": heading_text}
                current_chunk = section + "\n\n"
            else:
                # Add to current chunk
                if len(current_chunk) + len(section) > chunk_size and current_chunk:
                    # Save current chunk
                    chunks.append({
                        "content": current_chunk.strip(),
                        "metadata": current_metadata.copy()
                    })
                    current_chunk = section + "\n\n"
                else:
                    current_chunk += section + "\n\n"
        
        # Add final chunk
        if current_chunk:
            chunks.append({
                "content": current_chunk.strip(),
                "metadata": current_metadata.copy()
            })
        
        return chunks if chunks else [{
            "content": content[:1000],
            "metadata": {"section": "Full Document"}
        }]

simple_chunking_service = SimpleChunkingService()
