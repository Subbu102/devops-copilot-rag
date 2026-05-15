"""Constants for DevOps Copilot RAG"""

# RAG Constants
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 100
MIN_RELEVANCE_SCORE = 0.5
TOP_K_RESULTS = 5

# LLM Constants
DEFAULT_TEMPERATURE = 0.7
DEFAULT_MAX_TOKENS = 2048
DEFAULT_TOP_P = 0.9
TIMEOUT_SECONDS = 30

# Document Types
DOC_TYPES = {
    "kubernetes": "Kubernetes Documentation",
    "terraform": "Terraform Configuration",
    "helm": "Helm Charts",
    "runbook": "Runbook",
    "incident": "Incident Report"
}

# RAG Stages
RAG_STAGE_RETRIEVAL = "retrieval"
RAG_STAGE_RANKING = "ranking"
RAG_STAGE_GENERATION = "generation"
RAG_STAGE_FORMATTING = "formatting"

# Cache Keys
CACHE_KEY_EMBEDDINGS = "embeddings"
CACHE_KEY_RETRIEVAL = "retrieval"
CACHE_KEY_LLM_RESPONSE = "llm_response"

# Supported Data Sources
SUPPORTED_SOURCES = [
    "kubernetes",
    "terraform",
    "helm",
    "runbooks",
    "confluence",
    "github"
]

# PII Patterns
PII_PATTERNS = {
    "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
    "phone": r"\b\d{3}[-.]?\d{3}[-.]?\d{4}\b",
    "ssn": r"\b\d{3}-\d{2}-\d{4}\b",
    "ip_address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    "api_key": r"[A-Za-z0-9]{32,}"
}
