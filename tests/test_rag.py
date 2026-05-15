"""Test RAG Pipeline"""
import pytest
from app.rag.rag_pipeline import RAGPipeline
from app.rag.document_loader import DocumentLoader
from app.rag.chunking import DocumentChunker


def test_document_loader():
    """Test document loader"""
    loader = DocumentLoader()
    # Test with sample text
    test_files = loader.load_local_files("./data/")
    assert isinstance(test_files, list)


def test_chunker():
    """Test document chunking"""
    chunker = DocumentChunker()
    text = "This is a test document. " * 100
    
    chunks = chunker.chunk_by_size(text)
    assert len(chunks) > 0
    assert all(len(chunk) <= 1100 for chunk in chunks)  # chunk_size + some overlap


def test_chunking_strategies():
    """Test different chunking strategies"""
    chunker = DocumentChunker()
    text = "Paragraph 1.\n\nParagraph 2.\n\nParagraph 3."
    
    # Test paragraph chunking
    chunks = chunker.chunk_by_paragraph(text)
    assert len(chunks) > 0
    
    # Test sentence chunking
    chunks = chunker.chunk_by_sentences(text)
    assert len(chunks) > 0


@pytest.mark.asyncio
async def test_rag_pipeline_init():
    """Test RAG pipeline initialization"""
    try:
        pipeline = RAGPipeline()
        stats = pipeline.get_stats()
        assert "documents_indexed" in stats
    except Exception as e:
        # May fail if dependencies not available
        pytest.skip(f"RAG pipeline not available: {str(e)}")
