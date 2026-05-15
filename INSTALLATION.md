# DevOps Copilot RAG - Installation Guide

## System Requirements

- Python 3.11+
- Docker 20.10+
- Docker Compose 1.29+
- 8GB RAM minimum
- 20GB disk space

## Installation Steps

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/devops-copilot-rag.git
cd devops-copilot-rag
```

### 2. Environment Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
```bash
# Copy environment template
cp .env.example .env

# Edit .env with your settings
nano .env
```

### 4. HuggingFace Setup
```bash
# Get API key from https://huggingface.co/settings/tokens
# Add to .env: HF_API_KEY=hf_xxxxx
```

### 5. Docker Compose Setup
```bash
# Start all services
docker-compose up -d

# Verify services
docker-compose ps

# View logs
docker-compose logs -f app
```

### 6. Initialize Vector Store
```bash
# Load initial documents
python -m app.rag.document_loader
```

### 7. Verify Installation
```bash
# Check health endpoint
curl http://localhost:8000/health

# Access API documentation
# Open http://localhost:8000/docs
```

## Kubernetes Deployment

### Prerequisites
- kubectl configured
- Kubernetes cluster (1.20+)
- Container registry access

### Deploy
```bash
# Build and push image
docker build -t your-registry/devops-copilot-rag:latest .
docker push your-registry/devops-copilot-rag:latest

# Update deployment.yaml with your image
kubectl apply -f kubernetes/

# Verify deployment
kubectl get deployment devops-copilot
kubectl logs -f deployment/devops-copilot
```

## Troubleshooting

### Port Already in Use
```bash
# Find process using port
lsof -i :8000

# Kill process
kill -9 <PID>
```

### Memory Issues
```bash
# Increase Docker memory
docker update --memory 4g container-name
```

### Redis Connection Error
```bash
# Restart Redis
docker-compose restart redis

# Check Redis logs
docker-compose logs redis
```

## Support
- Check logs: `docker-compose logs -f app`
- Review documentation: `/docs` folder
- Open GitHub issue for bugs
