"""Embedding Generation"""
from typing import List, Union
import numpy as np
from sentence_transformers import SentenceTransformer
from app.config.settings import settings
from app.utils.logger import logger


class EmbeddingGenerator:
    """Generate embeddings for text using SentenceTransformers"""
    
    def __init__(self, model_name: str = settings.EMBEDDING_MODEL):
        try:
            logger.info(f"Loading embedding model: {model_name}")
            self.model = SentenceTransformer(model_name)
            self.model_name = model_name
            self.embedding_dim = self.model.get_sentence_embedding_dimension()
            logger.info(f"Model loaded. Embedding dimension: {self.embedding_dim}")
        except Exception as e:
            logger.error(f"Error loading embedding model: {str(e)}")
            raise
    
    def embed_text(self, text: str) -> np.ndarray:
        """Generate embedding for a single text"""
        try:
            embedding = self.model.encode(text, convert_to_numpy=True)
            return embedding
        except Exception as e:
            logger.error(f"Error generating embedding: {str(e)}")
            raise
    
    def embed_texts(self, texts: List[str], batch_size: int = 32) -> List[np.ndarray]:
        """Generate embeddings for multiple texts"""
        try:
            embeddings = self.model.encode(texts, batch_size=batch_size, convert_to_numpy=True)
            return embeddings.tolist()
        except Exception as e:
            logger.error(f"Error generating embeddings: {str(e)}")
            raise
    
    def embed_documents(self, documents: List[dict]) -> List[dict]:
        """Add embeddings to documents"""
        try:
            texts = [doc.get('content', '') for doc in documents]
            embeddings = self.embed_texts(texts)
            
            for doc, embedding in zip(documents, embeddings):
                doc['embedding'] = embedding
            
            logger.info(f"Generated embeddings for {len(documents)} documents")
            return documents
        except Exception as e:
            logger.error(f"Error embedding documents: {str(e)}")
            raise
    
    def get_model_info(self) -> dict:
        """Get information about the embedding model"""
        return {
            "model_name": self.model_name,
            "embedding_dimension": self.embedding_dim,
            "max_seq_length": self.model.get_max_seq_length()
        }
    
    def similarity(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """Calculate cosine similarity between two embeddings"""
        from scipy.spatial.distance import cosine
        return 1 - cosine(embedding1, embedding2)
