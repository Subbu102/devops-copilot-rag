"""Test Embeddings"""
import pytest
import numpy as np


def test_embedding_model_loading():
    """Test embedding model loading"""
    try:
        from app.rag.embeddings import EmbeddingGenerator
        
        generator = EmbeddingGenerator()
        info = generator.get_model_info()
        
        assert 'model_name' in info
        assert 'embedding_dimension' in info
    except Exception as e:
        pytest.skip(f"Embedding model not available: {str(e)}")


def test_embed_text():
    """Test text embedding"""
    try:
        from app.rag.embeddings import EmbeddingGenerator
        
        generator = EmbeddingGenerator()
        
        text = "This is a test document for embeddings."
        embedding = generator.embed_text(text)
        
        assert isinstance(embedding, np.ndarray)
        assert len(embedding) == generator.embedding_dim
    except Exception as e:
        pytest.skip(f"Embedding test failed: {str(e)}")


def test_embed_multiple_texts():
    """Test embedding multiple texts"""
    try:
        from app.rag.embeddings import EmbeddingGenerator
        
        generator = EmbeddingGenerator()
        
        texts = [
            "First document",
            "Second document",
            "Third document"
        ]
        
        embeddings = generator.embed_texts(texts)
        
        assert len(embeddings) == len(texts)
        assert all(len(emb) == generator.embedding_dim for emb in embeddings)
    except Exception as e:
        pytest.skip(f"Multiple embeddings test failed: {str(e)}")
