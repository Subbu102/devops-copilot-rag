"""Document Chunking Strategies"""
from typing import List, Dict, Any
from app.config.constants import CHUNK_SIZE, CHUNK_OVERLAP
from app.utils.logger import logger


class DocumentChunker:
    """Split documents into chunks for embedding"""
    
    def __init__(self, chunk_size: int = CHUNK_SIZE, chunk_overlap: int = CHUNK_OVERLAP):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def chunk_by_size(self, text: str) -> List[str]:
        """Split text into fixed-size chunks with overlap"""
        chunks = []
        stride = self.chunk_size - self.chunk_overlap
        
        for i in range(0, len(text), stride):
            chunk = text[i:i + self.chunk_size]
            if chunk.strip():  # Skip empty chunks
                chunks.append(chunk)
        
        logger.info(f"Created {len(chunks)} chunks from text")
        return chunks
    
    def chunk_by_paragraph(self, text: str) -> List[str]:
        """Split text by paragraphs"""
        paragraphs = text.split('\n\n')
        chunks = []
        current_chunk = ""
        
        for paragraph in paragraphs:
            if len(current_chunk) + len(paragraph) < self.chunk_size:
                current_chunk += paragraph + "\n\n"
            else:
                if current_chunk.strip():
                    chunks.append(current_chunk.strip())
                current_chunk = paragraph + "\n\n"
        
        if current_chunk.strip():
            chunks.append(current_chunk.strip())
        
        return chunks
    
    def chunk_by_sentences(self, text: str) -> List[str]:
        """Split text by sentences"""
        import re
        sentences = re.split(r'(?<=[.!?])\s+', text)
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            if len(current_chunk) + len(sentence) < self.chunk_size:
                current_chunk += sentence + " "
            else:
                if current_chunk.strip():
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + " "
        
        if current_chunk.strip():
            chunks.append(current_chunk.strip())
        
        return chunks
    
    def chunk_yaml_config(self, yaml_content: str) -> List[str]:
        """Split YAML configuration into logical chunks"""
        lines = yaml_content.split('\n')
        chunks = []
        current_chunk = []
        
        for line in lines:
            current_chunk.append(line)
            
            # Start new chunk at top-level YAML keys
            if line and not line.startswith(' ') and current_chunk != [line]:
                chunks.append('\n'.join(current_chunk[:-1]))
                current_chunk = [line]
        
        if current_chunk:
            chunks.append('\n'.join(current_chunk))
        
        return [c.strip() for c in chunks if c.strip()]
    
    def chunk_code(self, code_content: str) -> List[str]:
        """Split code into logical chunks (functions/classes)"""
        import re
        
        # Split by function or class definitions
        pattern = r'^(def |class |async def )'
        chunks = re.split(pattern, code_content, flags=re.MULTILINE)
        
        result = []
        for i in range(1, len(chunks), 2):
            if i + 1 < len(chunks):
                chunk = chunks[i] + chunks[i + 1]
                if chunk.strip():
                    result.append(chunk.strip())
        
        return result if result else [code_content]
