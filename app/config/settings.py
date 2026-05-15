"""Settings Configuration for DevOps Copilot RAG"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application Settings"""
    
    # FastAPI
    FASTAPI_HOST: str = "0.0.0.0"
    FASTAPI_PORT: int = 8000
    DEBUG: bool = True
    
    # HuggingFace
    HF_API_KEY: str = ""
    HF_MODEL_NAME: str = "meta-llama/Llama-2-7b-chat-hf"
    
    # Vector Store
    CHROMA_DB_PATH: str = "./vector_store/chroma_db"
    CHROMA_COLLECTION_NAME: str = "devops_copilot"
    
    # Embedding Model
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    # MLflow
    MLFLOW_TRACKING_URI: str = "http://localhost:5000"
    MLFLOW_EXPERIMENT_NAME: str = "devops-copilot-rag"
    
    # Redis
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_CACHE_TTL: int = 3600
    
    # Kubernetes
    KUBECONFIG_PATH: Optional[str] = None
    
    # Observability
    JAEGER_HOST: str = "localhost"
    JAEGER_PORT: int = 6831
    LOG_LEVEL: str = "INFO"
    
    # Security
    SECRET_KEY: str = "your_secret_key_here"
    ENABLE_PII_MASKING: bool = True
    
    # Data Paths
    DATA_DIR: str = "./data"
    KUBERNETES_DOCS_PATH: str = "./data/kubernetes_docs"
    TERRAFORM_DOCS_PATH: str = "./data/terraform_docs"
    HELM_DOCS_PATH: str = "./data/helm_docs"
    RUNBOOKS_PATH: str = "./data/runbooks"
    INCIDENTS_PATH: str = "./data/incidents"
    
    # API
    API_TIMEOUT: int = 30
    MAX_TOKENS: int = 2048
    TEMPERATURE: float = 0.7
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()
