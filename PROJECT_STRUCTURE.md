# Project Structure

## Directory Overview

```
devops-copilot-rag/
│
├── app/                          # Main application package
│   ├── __init__.py
│   │
│   ├── api/                      # FastAPI routes and models
│   │   ├── routes.py            # API endpoint definitions
│   │   ├── request_models.py    # Pydantic request schemas
│   │   └── response_models.py   # Pydantic response schemas
│   │
│   ├── rag/                      # RAG pipeline components
│   │   ├── document_loader.py   # Load documents from various sources
│   │   ├── chunking.py          # Document chunking strategies
│   │   ├── embeddings.py        # Generate and manage embeddings
│   │   ├── vector_store.py      # Chroma vector store integration
│   │   ├── retriever.py         # Semantic search and retrieval
│   │   └── rag_pipeline.py      # Orchestrate RAG pipeline
│   │
│   ├── llm/                      # LLM inference and prompting
│   │   ├── huggingface_client.py# HuggingFace model interface
│   │   ├── prompt_template.py   # Prompt template management
│   │   ├── llm_inference.py     # LLM inference engine
│   │   └── output_formatter.py  # Format LLM outputs
│   │
│   ├── ingestion/                # Data source loaders
│   │   ├── terraform_loader.py  # Load Terraform configs
│   │   ├── kubernetes_loader.py # Load K8s manifests
│   │   ├── helm_loader.py       # Load Helm charts
│   │   ├── runbook_loader.py    # Load runbooks
│   │   └── confluence_loader.py # Load from Confluence
│   │
│   ├── security/                 # Security features
│   │   ├── pii_masking.py       # PII detection and masking
│   │   ├── prompt_guardrails.py # Prompt injection prevention
│   │   └── secret_filter.py     # Secret/credential filtering
│   │
│   ├── observability/            # Monitoring and tracing
│   │   ├── metrics.py           # Prometheus metrics
│   │   ├── tracing.py           # Jaeger distributed tracing
│   │   ├── mlflow_tracker.py    # MLflow experiment tracking
│   │   └── logging_config.py    # Logging configuration
│   │
│   ├── evaluation/               # Evaluation and testing
│   │   ├── ragas_eval.py        # RAGAS metrics evaluation
│   │   ├── prompt_eval.py       # Prompt quality evaluation
│   │   └── benchmark.py         # Performance benchmarking
│   │
│   ├── cache/                    # Caching layer
│   │   └── redis_cache.py       # Redis caching implementation
│   │
│   ├── config/                   # Configuration
│   │   ├── settings.py          # Application settings
│   │   └── constants.py         # Project constants
│   │
│   └── utils/                    # Utilities
│       ├── logger.py            # Logging setup
│       └── helper.py            # Helper functions
│
├── data/                         # Document data (not in repo)
│   ├── kubernetes_docs/         # K8s documentation
│   ├── terraform_docs/          # Terraform configs
│   ├── helm_docs/               # Helm charts
│   ├── runbooks/                # Incident runbooks
│   └── incidents/               # Incident reports
│
├── prompts/                      # LLM prompt templates
│   ├── system_prompt.txt
│   ├── sre_prompt.txt
│   └── remediation_prompt.txt
│
├── vector_store/                 # Vector database (local)
│   └── chroma_db/               # Chroma persistent storage
│
├── notebooks/                    # Jupyter notebooks
│   ├── embedding_testing.ipynb
│   └── prompt_testing.ipynb
│
├── kubernetes/                   # K8s deployment files
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── ingress.yaml
│   ├── configmap.yaml
│   └── secrets.yaml
│
├── helm-chart/                   # Helm chart
│   ├── Chart.yaml
│   ├── values.yaml
│   └── templates/
│
├── monitoring/                   # Monitoring configs
│   ├── prometheus.yml
│   ├── grafana-dashboard.json
│   └── alert-rules.yaml
│
├── .github/
│   └── workflows/                # GitHub Actions
│       ├── ci.yml               # CI pipeline
│       └── cd.yml               # CD pipeline
│
├── tests/                        # Test suite
│   ├── conftest.py              # Pytest configuration
│   ├── test_api.py              # API tests
│   ├── test_rag.py              # RAG pipeline tests
│   ├── test_llm.py              # LLM tests
│   └── test_embeddings.py       # Embedding tests
│
├── docs/                         # Documentation
│   ├── architecture.md
│   ├── screenshots/
│   └── demo-video.mp4
│
├── .env.example                  # Environment template
├── .gitignore                    # Git ignore rules
├── Dockerfile                    # Docker image
├── docker-compose.yml            # Docker Compose setup
├── requirements.txt              # Python dependencies
├── main.py                       # Application entry point
├── Makefile                      # Build automation
├── README.md                     # Project README
├── INSTALLATION.md               # Installation guide
└── PROJECT_STRUCTURE.md          # This file
```

## Key Components

### API Module (`app/api/`)
- RESTful API endpoints for querying and document management
- Pydantic models for request/response validation
- Health checks and metrics endpoints

### RAG Pipeline (`app/rag/`)
- Complete retrieval-augmented generation system
- Document loading from multiple sources
- Semantic search using embeddings
- Integration with LLM for answer generation

### LLM Module (`app/llm/`)
- HuggingFace model integration
- Prompt template management
- Multiple prompting strategies (RAG, few-shot, chain-of-thought)
- Output formatting and post-processing

### Ingestion System (`app/ingestion/`)
- Multi-format document loading
- Kubernetes manifests, Terraform configs, Helm charts
- Runbooks and incident reports
- Confluence integration

### Security (`app/security/`)
- PII detection and masking
- Prompt injection prevention
- Secret filtering and credential masking

### Observability (`app/observability/`)
- Prometheus metrics collection
- Distributed tracing with Jaeger
- MLflow experiment tracking
- Structured logging

## Configuration Files

- **.env** - Environment variables for local development
- **requirements.txt** - Python package dependencies
- **Dockerfile** - Container image definition
- **docker-compose.yml** - Multi-container orchestration
- **Makefile** - Common development tasks
- **kubernetes/*.yaml** - K8s manifests
- **helm-chart/** - Helm deployment chart

## Data Directories

- **data/** - Document corpus (not tracked in git)
- **vector_store/** - Persistent Chroma vector storage
- **logs/** - Application logs
- **mlruns/** - MLflow experiment tracking data

## Development Workflow

1. Install dependencies: `make install`
2. Setup environment: `make setup`
3. Run development server: `make dev`
4. Run tests: `make test`
5. Format code: `make format`
6. Deploy: `make docker-up` or `make k8s-deploy`
