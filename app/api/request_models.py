"""Request Models for API"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class QueryRequest(BaseModel):
    """Query Request Model"""
    query: str = Field(..., description="User query for DevOps assistance")
    context: Optional[Dict[str, Any]] = Field(None, description="Additional context")
    include_sources: bool = Field(True, description="Include source documents in response")
    max_results: int = Field(5, ge=1, le=20, description="Maximum number of results")
    use_cache: bool = Field(True, description="Use cached results if available")


class DocumentUploadRequest(BaseModel):
    """Document Upload Request Model"""
    document_type: str = Field(..., description="Type of document (kubernetes, terraform, helm, etc.)")
    content: str = Field(..., description="Document content")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata")
    source_url: Optional[str] = Field(None, description="Source URL of document")


class HealthCheckRequest(BaseModel):
    """Health Check Request Model"""
    include_dependencies: bool = Field(False, description="Include dependency health checks")


class EvaluationRequest(BaseModel):
    """Evaluation Request Model"""
    question: str = Field(..., description="Test question")
    expected_answer: str = Field(..., description="Expected answer")
    generated_answer: str = Field(..., description="Generated answer by RAG")
    retrieved_documents: List[str] = Field(..., description="Retrieved document IDs")


class BatchProcessRequest(BaseModel):
    """Batch Processing Request Model"""
    queries: List[str] = Field(..., description="List of queries to process")
    process_async: bool = Field(True, description="Process asynchronously")
