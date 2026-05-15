"""Response Models for API"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class SourceDocument(BaseModel):
    """Source Document Model"""
    document_id: str = Field(..., description="Unique document ID")
    document_type: str = Field(..., description="Type of document")
    title: str = Field(..., description="Document title")
    relevance_score: float = Field(..., description="Relevance score (0-1)")
    snippet: str = Field(..., description="Document snippet")
    metadata: Optional[Dict[str, Any]] = None


class QueryResponse(BaseModel):
    """Query Response Model"""
    query: str = Field(..., description="Original query")
    answer: str = Field(..., description="Generated answer")
    confidence_score: float = Field(..., description="Confidence score (0-1)")
    processing_time_ms: float = Field(..., description="Processing time in milliseconds")
    sources: List[SourceDocument] = Field(..., description="Retrieved source documents")
    recommendations: List[str] = Field(default_factory=list, description="Additional recommendations")


class HealthCheckResponse(BaseModel):
    """Health Check Response Model"""
    status: str = Field(..., description="Overall health status (healthy/degraded/unhealthy)")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    services: Dict[str, str] = Field(..., description="Individual service statuses")
    message: Optional[str] = None


class DocumentUploadResponse(BaseModel):
    """Document Upload Response Model"""
    document_id: str = Field(..., description="ID of uploaded document")
    status: str = Field(..., description="Upload status")
    message: str = Field(..., description="Response message")
    chunks_created: int = Field(..., description="Number of chunks created")


class ErrorResponse(BaseModel):
    """Error Response Model"""
    error_code: str = Field(..., description="Error code")
    message: str = Field(..., description="Error message")
    details: Optional[Dict[str, Any]] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class BatchProcessResponse(BaseModel):
    """Batch Processing Response Model"""
    batch_id: str = Field(..., description="Unique batch ID")
    status: str = Field(..., description="Batch processing status")
    total_queries: int = Field(..., description="Total number of queries")
    processed: int = Field(..., description="Number of processed queries")
    results: List[QueryResponse] = Field(..., description="Query results")


class MetricsResponse(BaseModel):
    """Metrics Response Model"""
    total_queries: int = Field(..., description="Total queries processed")
    average_response_time_ms: float = Field(..., description="Average response time")
    cache_hit_rate: float = Field(..., description="Cache hit rate")
    documents_indexed: int = Field(..., description="Number of indexed documents")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
