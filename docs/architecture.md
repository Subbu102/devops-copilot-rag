# DevOps Copilot RAG - Architecture Documentation

## System Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                      User/Client Layer                        │
│           (Web UI, CLI, Mobile, or API Client)               │
└────────────────────────────┬─────────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────────┐
│                    API Layer (FastAPI)                        │
│  - /api/v1/query         - /api/v1/upload                    │
│  - /api/v1/health        - /api/v1/metrics                   │
└────┬───────────────────────────────────────────────────────┬─┘
     │                                                         │
┌────▼──────────────────┐     ┌──────────────────┐    ┌──────▼──────────────┐
│   RAG Pipeline        │     │  Security Layer  │    │  Observability     │
│  ┌─────────────────┐  │     │ ┌──────────────┐ │    │  ┌──────────────┐  │
│  │ Retriever       │  │     │ │ PII Masking  │ │    │  │ Metrics      │  │
│  │ Document Loader │  │     │ │ Sec Filter   │ │    │  │ Tracing      │  │
│  │ Chunker         │  │     │ │ Guardrails   │ │    │  │ Logging      │  │
│  │ Embeddings      │  │     │ └──────────────┘ │    │  │ MLflow       │  │
│  │ Vector Store    │  │     │                  │    │  └──────────────┘  │
│  └────────┬────────┘  │     └──────────────────┘    └─────────────────────┘
└───────────┼───────────┘
            │
        ┌───▼──────────────────┐
        │  LLM Inference       │
        │ ┌──────────────────┐ │
        │ │ HuggingFace      │ │
        │ │ Prompt Templates │ │
        │ │ Output Formatting│ │
        │ └──────────────────┘ │
        └─────────┬────────────┘
                  │
        ┌─────────▼──────────┐
        │  Caching Layer     │
        │  (Redis)           │
        └─────────┬──────────┘
                  │
        ┌─────────▼──────────────────┐
        │  Data Layer                │
        │ ┌──────────────────────┐  │
        │ │ Vector Store (Chroma)│  │
        │ │ - Embeddings         │  │
        │ │ - Documents          │  │
        │ │ - Metadata           │  │
        │ └──────────────────────┘  │
        └──────────────────────────┘
```

## Data Flow

### Query Flow
1. User submits query via API
2. Query validated by security layer
3. Query embedded and sent to retriever
4. Relevant documents retrieved from vector store
5. Retrieved documents fed to LLM with prompt
6. LLM generates answer
7. Output formatted and returned to user
8. Metrics and traces recorded

### Ingestion Flow
1. Document uploaded or loaded from source
2. Content security checked (secrets, PII)
3. Document chunked based on type
4. Chunks embedded using sentence transformer
5. Embeddings stored in Chroma vector store
6. Metadata indexed for filtering
7. Metrics updated

## Key Technologies

### Core Components
- **Framework**: FastAPI for REST API
- **LLM**: HuggingFace models (Llama 2, etc.)
- **Embeddings**: Sentence Transformers
- **Vector DB**: Chroma
- **Caching**: Redis

### Data Pipeline
- **Document Loading**: Multiple format support
- **Chunking**: Adaptive chunking strategies
- **Embeddings**: Semantic similarity search
- **Retrieval**: Hybrid search with metadata filtering

### Observability
- **Metrics**: Prometheus with custom metrics
- **Tracing**: Jaeger distributed tracing
- **Logging**: Structured JSON logging
- **Experiment Tracking**: MLflow

### Infrastructure
- **Containerization**: Docker
- **Orchestration**: Kubernetes, Helm
- **Monitoring**: Prometheus + Grafana
- **CI/CD**: GitHub Actions

## Component Details

### RAG Pipeline
```
Query → Embedding → Retrieval → LLM → Formatting → Response
                    ↓
              Vector Store
                    ↓
              Chroma Database
```

### LLM Inference
```
Context + Query + Prompt Template → HF Model → Answer
                                    ↓
                            Prompt Engineering
                            (Few-shot, CoT, RAG)
```

### Security Pipeline
```
Input → PII Detection → Secret Filtering → Prompt Validation → Processing
Output → PII Masking → Secret Masking → Safe Output
```

## Deployment Architecture

### Docker Compose (Development)
```
App (FastAPI)
↓
Redis (Cache)
↓
Chroma (Vector Store)
↓
Prometheus (Metrics)
↓
Grafana (Dashboards)
↓
Jaeger (Tracing)
```

### Kubernetes (Production)
```
Ingress
↓
Service
↓
Deployment (3+ replicas)
↓
ConfigMap (Configuration)
↓
Secret (Credentials)
↓
PVC (Persistent Storage)
```

## Scalability Considerations

### Horizontal Scaling
- Multiple API replicas via K8s deployment
- Load balancing via service mesh
- Redis cluster for caching
- Chroma distributed deployment

### Vertical Scaling
- Resource limits configurable
- Memory optimization for embeddings
- Batch processing capabilities
- Async query processing

## Performance Optimizations

### Caching
- Query result caching in Redis
- Embedding caching
- Document metadata caching
- TTL-based cache expiration

### Search
- Vector indexing in Chroma (HNSW)
- Hybrid search combining semantic + metadata
- Query embedding reuse
- Batch retrieval

### Processing
- Async API endpoints
- Background task processing
- Batch embedding generation
- Lazy loading of models

## Security Considerations

### Data Protection
- PII detection and masking
- Secret credential filtering
- Encrypted Redis connections
- HTTPS/TLS for API
- Input validation and sanitization

### Access Control
- API authentication (API keys)
- Role-based access control
- Rate limiting
- Audit logging

### Monitoring
- Security event logging
- Anomaly detection
- Rate limit monitoring
- Failed auth attempt tracking
