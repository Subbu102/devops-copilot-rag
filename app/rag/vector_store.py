"""Vector Store Management using Chroma"""
from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings
from app.config.settings import settings as app_settings
from app.utils.logger import logger


class VectorStore:
    """Manage vector embeddings using Chroma"""
    
    def __init__(self, collection_name: str = app_settings.CHROMA_COLLECTION_NAME):
        try:
            # Initialize Chroma client
            chroma_settings = Settings(
                chroma_db_impl="duckdb_parquet",
                persist_directory=app_settings.CHROMA_DB_PATH,
                anonymized_telemetry=False
            )
            
            self.client = chromadb.Client(chroma_settings)
            self.collection_name = collection_name
            self.collection = self.client.get_or_create_collection(
                name=collection_name,
                metadata={"hnsw:space": "cosine"}
            )
            
            logger.info(f"Initialized vector store: {collection_name}")
        except Exception as e:
            logger.error(f"Error initializing vector store: {str(e)}")
            raise
    
    def add_documents(self, documents: List[Dict[str, Any]]) -> List[str]:
        """Add documents with embeddings to vector store"""
        try:
            ids = []
            embeddings = []
            metadatas = []
            documents_text = []
            
            for i, doc in enumerate(documents):
                doc_id = f"doc_{self.collection.count() + i}"
                ids.append(doc_id)
                embeddings.append(doc.get('embedding'))
                documents_text.append(doc.get('content', ''))
                metadatas.append(doc.get('metadata', {}))
            
            self.collection.add(
                ids=ids,
                embeddings=embeddings,
                documents=documents_text,
                metadatas=metadatas
            )
            
            logger.info(f"Added {len(documents)} documents to vector store")
            return ids
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
            raise
    
    def search(self, query_embedding: List[float], top_k: int = 5) -> List[Dict[str, Any]]:
        """Search for similar documents"""
        try:
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k,
                include=['documents', 'metadatas', 'distances']
            )
            
            # Convert distances to similarity scores
            retrieved_docs = []
            if results['ids'] and len(results['ids']) > 0:
                for doc_id, doc_text, metadata, distance in zip(
                    results['ids'][0],
                    results['documents'][0],
                    results['metadatas'][0],
                    results['distances'][0]
                ):
                    # Convert distance to similarity (1 - distance for cosine)
                    similarity = 1 - distance
                    retrieved_docs.append({
                        'id': doc_id,
                        'content': doc_text,
                        'similarity': similarity,
                        'metadata': metadata
                    })
            
            return retrieved_docs
        except Exception as e:
            logger.error(f"Error searching vector store: {str(e)}")
            raise
    
    def delete_document(self, document_id: str) -> bool:
        """Delete a document from vector store"""
        try:
            self.collection.delete(ids=[document_id])
            logger.info(f"Deleted document: {document_id}")
            return True
        except Exception as e:
            logger.error(f"Error deleting document: {str(e)}")
            return False
    
    def get_document(self, document_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a specific document"""
        try:
            result = self.collection.get(ids=[document_id])
            if result['ids']:
                return {
                    'id': result['ids'][0],
                    'content': result['documents'][0],
                    'metadata': result['metadatas'][0]
                }
            return None
        except Exception as e:
            logger.error(f"Error retrieving document: {str(e)}")
            return None
    
    def count_documents(self) -> int:
        """Get total number of documents in vector store"""
        return self.collection.count()
    
    def clear_collection(self) -> bool:
        """Clear all documents from collection"""
        try:
            # Delete collection and recreate
            self.client.delete_collection(name=self.collection_name)
            self.collection = self.client.get_or_create_collection(
                name=self.collection_name,
                metadata={"hnsw:space": "cosine"}
            )
            logger.info(f"Cleared collection: {self.collection_name}")
            return True
        except Exception as e:
            logger.error(f"Error clearing collection: {str(e)}")
            return False
