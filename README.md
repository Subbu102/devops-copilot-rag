# DevOps Copilot RAG

An AI-powered assistant for DevOps, Infrastructure, and Kubernetes troubleshooting using Retrieval-Augmented Generation (RAG).

## Overview

DevOps Copilot RAG is a cutting-edge platform that leverages large language models combined with retrieval-augmented generation to provide intelligent, context-aware assistance for:

- **Kubernetes Management**: Deployment troubleshooting, pod debugging, configuration optimization
- **Infrastructure as Code**: Terraform best practices, Helm chart management, YAML validation
- **DevOps Workflows**: CI/CD pipeline optimization, container management, monitoring setup
- **Incident Response**: Root cause analysis, remediation steps, runbook automation

## Features

✨ **Key Features:**
- RAG-powered intelligent querying using semantic search
- Multi-source document ingestion (Kubernetes, Terraform, Helm, Confluence)
- Real-time processing with caching optimization
- Security features: PII masking, secret filtering, prompt guardrails
- Comprehensive evaluation using RAGAS metrics
- MLflow experiment tracking and monitoring
- Distributed tracing with Jaeger
- Prometheus metrics and Grafana dashboards
- Fully containerized with Docker and Kubernetes support

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface / API                      │
│                    (FastAPI + Uvicorn)                       │
└──────────────────────────┬──────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
   ┌────▼────┐      ┌──────▼──────┐   ┌──────▼──────┐
   │   RAG   │      │    LLM      │   │  Security   │
   │Pipeline │      │  Inference  │   │   Filters   │
   └────┬────┘      └──────┬──────┘   └──────┬──────┘
        │                  │                  │
   ┌────▼───────────────────▼──────────────────▼──┐
   │           Vector Store (Chroma)              │
   │         Document Embeddings & Search         │
   └─────────────────────────────────────────────┘
        │                  │
        │         ┌────────┴────────┐
        │         │                 │
   ┌────▼──┐  ┌───▼───┐    ┌────────▼────────┐
   │Ingestion│  │Cache  │    │  Observability │
   │System   │  │(Redis)│    │  (MLflow, etc) │
   └─────────┘  └───────┘    └─────────────────┘
```

## Quick Start

### Prerequisites
- Python 3.11+
- Docker & Docker Compose
- Kubernetes cluster (optional, for deployment)
- HuggingFace API key

### Installation

1. **Clone repository**
```bash
git clone https://github.com/yourusername/devops-copilot-rag.git
cd devops-copilot-rag
```

2. **Setup environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. **Configure settings**
```bash
cp .env.example .env
# Edit .env with your settings
```

4. **Start with Docker Compose**
```bash
docker-compose up -d
```

5. **Access the application**
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Grafana: http://localhost:3000
- Jaeger: http://localhost:16686

## API Endpoints

### Query DevOps Copilot
```bash
POST /api/v1/query
Content-Type: application/json

{
  "query": "How do I troubleshoot a pod crash?",
  "context": {},
  "include_sources": true,
  "max_results": 5
}
```

### Upload Documents
```bash
POST /api/v1/upload
Content-Type: application/json

{
  "document_type": "kubernetes",
  "content": "YAML content here...",
  "metadata": {}
}
```

### Health Check
```bash
GET /api/v1/health
```

### Get Metrics
```bash
GET /api/v1/metrics
```

## Configuration

Edit `.env` file to configure:

```env
# FastAPI
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000
DEBUG=True

# HuggingFace
HF_API_KEY=your_api_key
HF_MODEL_NAME=meta-llama/Llama-2-7b-chat-hf

# Vector Store
CHROMA_DB_PATH=./vector_store/chroma_db
CHROMA_COLLECTION_NAME=devops_copilot

# Redis Cache
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_CACHE_TTL=3600

# Security
ENABLE_PII_MASKING=True
```

## Deployment

### Docker
```bash
docker build -t devops-copilot-rag:latest .
docker run -p 8000:8000 devops-copilot-rag:latest
```

### Kubernetes
```bash
kubectl apply -f kubernetes/
kubectl port-forward svc/devops-copilot 8000:80
```

### Helm Chart
```bash
helm install devops-copilot ./helm-chart
```

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_api.py
```

## Monitoring

- **Prometheus Metrics**: http://localhost:9090
- **Grafana Dashboards**: http://localhost:3000
- **Jaeger Traces**: http://localhost:16686
- **MLflow Experiments**: http://localhost:5000

## Development

### Project Structure
```
devops-copilot-rag/
├── app/
│   ├── api/              # FastAPI routes and models
│   ├── rag/              # RAG pipeline components
│   ├── llm/              # LLM inference and prompting
│   ├── ingestion/        # Document loaders
│   ├── security/         # Security features
│   ├── observability/    # Monitoring and tracing
│   ├── evaluation/       # RAGAS evaluation
│   ├── cache/            # Caching layer
│   ├── config/           # Configuration
│   └── utils/            # Utilities
├── kubernetes/           # K8s manifests
├── helm-chart/           # Helm chart
├── tests/                # Test suite
├── docs/                 # Documentation
└── monitoring/           # Monitoring configs
```

### Adding New Features

1. Create feature branch
2. Implement feature with tests
3. Update documentation
4. Submit pull request

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For issues and questions:
- Open GitHub issues
- Check documentation in `/docs`
- Review example usage in `/notebooks`

## Acknowledgments

- Built with FastAPI, ChromaDB, HuggingFace, and Langchain
- Evaluation powered by RAGAS
- Monitoring with Prometheus, Grafana, and Jaeger
