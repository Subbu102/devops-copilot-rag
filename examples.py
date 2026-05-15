# DevOps Copilot RAG - Development Examples

## Example 1: Basic Query

```python
from app.rag.rag_pipeline import RAGPipeline

# Initialize pipeline
pipeline = RAGPipeline()

# Query the system
response = pipeline.query("How do I fix a CrashLoopBackOff pod?")

print(response)
# Output:
# {
#   'query': 'How do I fix a CrashLoopBackOff pod?',
#   'answer': '...',
#   'sources': [...],
#   'confidence': 0.95
# }
```

## Example 2: Document Ingestion

```python
from app.rag.document_loader import DocumentLoader
from app.rag.rag_pipeline import RAGPipeline

# Load documents
loader = DocumentLoader()
docs = loader.load_kubernetes_configs('./data/kubernetes_docs')

# Ingest into RAG
pipeline = RAGPipeline()
doc_ids = pipeline.ingest_documents(docs)

print(f"Ingested {len(doc_ids)} documents")
```

## Example 3: Custom Prompting

```python
from app.llm.llm_inference import LLMInference
from app.rag.retriever import Retriever

# Get relevant context
retriever = Retriever()
docs = retriever.retrieve("Terraform best practices")

# Generate response with custom approach
llm = LLMInference()
answer = llm.chain_of_thought(
    query="What are Terraform best practices?",
    context="\n".join([d['content'] for d in docs])
)

print(answer)
```

## Example 4: Evaluation

```python
from app.evaluation.ragas_eval import RAGASEvaluator

evaluator = RAGASEvaluator()

scores = evaluator.evaluate_response(
    question="How do I deploy to Kubernetes?",
    answer="Use kubectl apply -f deployment.yaml",
    context=["Kubernetes uses declarative manifests..."]
)

print(scores)
# Output:
# {
#   'faithfulness': 0.92,
#   'answer_relevancy': 0.89,
#   'context_relevancy': 0.95,
#   'context_precision': 0.88
# }
```

## Example 5: Security Features

```python
from app.security.pii_masking import PIIMasking
from app.security.secret_filter import SecretFilter

# Mask PII
pii_masker = PIIMasking()
masked_text = pii_masker.mask_pii("Contact john@example.com at 555-1234")
print(masked_text)
# Output: "Contact [EMAIL] at [PHONE]"

# Filter secrets
secret_filter = SecretFilter()
filtered = secret_filter.filter_secrets("password: abc123xyz!")
print(filtered)
# Output: "password: [PASSWORD_REDACTED]!"
```

## Example 6: Caching

```python
from app.cache.redis_cache import RedisCache

cache = RedisCache()

# Store result
cache.set("query:1", {"answer": "...", "sources": [...]})

# Retrieve result
result = cache.get("query:1")

# Check stats
stats = cache.get_stats()
print(f"Memory used: {stats['used_memory']}")
```

## Example 7: API Usage

```bash
# Query the API
curl -X POST http://localhost:8000/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "How do I debug a Kubernetes pod?",
    "max_results": 5,
    "include_sources": true
  }'

# Upload a document
curl -X POST http://localhost:8000/api/v1/upload \
  -H "Content-Type: application/json" \
  -d '{
    "document_type": "kubernetes",
    "content": "apiVersion: v1...",
    "metadata": {"source": "github"}
  }'

# Check health
curl http://localhost:8000/api/v1/health

# Get metrics
curl http://localhost:8000/api/v1/metrics
```

## Example 8: Testing

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# Test API
response = client.post("/api/v1/query", json={
    "query": "Test query"
})

assert response.status_code == 200
assert "answer" in response.json()
```

## Example 9: Monitoring

Access monitoring interfaces:
- **Grafana**: http://localhost:3000 (admin/admin)
- **Jaeger**: http://localhost:16686
- **Prometheus**: http://localhost:9090
- **API Docs**: http://localhost:8000/docs

## Example 10: Batch Processing

```bash
# Process multiple queries
curl -X POST http://localhost:8000/api/v1/batch-process \
  -H "Content-Type: application/json" \
  -d '{
    "queries": [
      "What is Kubernetes?",
      "How to deploy with Terraform?",
      "Helm best practices?"
    ],
    "process_async": true
  }'
```
