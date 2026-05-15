"""Retriever for RAG"""
from typing import List, Dict, Any, Optional
from app.rag.embeddings import EmbeddingGenerator
from app.rag.vector_store import VectorStore
from app.config.constants import TOP_K_RESULTS, MIN_RELEVANCE_SCORE
from app.utils.logger import logger


class Retriever:
    """Retrieve relevant documents for a query"""
    
    def __init__(self):
        try:
            self.embedding_generator = EmbeddingGenerator()
            self.vector_store = VectorStore()
            logger.info("Retriever initialized")
        except Exception as e:
            logger.error(f"Error initializing retriever: {str(e)}")
            raise
    
    def retrieve(self, query: str, top_k: int = TOP_K_RESULTS) -> List[Dict[str, Any]]:
        """Retrieve relevant documents for a query"""
        try:
            # Generate embedding for query
            query_embedding = self.embedding_generator.embed_text(query)
            
            # Search vector store
            results = self.vector_store.search(
                query_embedding=query_embedding.tolist(),
                top_k=top_k
            )
            
            # Filter by relevance score
            relevant_docs = [
                doc for doc in results 
                if doc['similarity'] >= MIN_RELEVANCE_SCORE
            ]
            
            logger.info(f"Retrieved {len(relevant_docs)} relevant documents for query")
            return relevant_docs
        except Exception as e:
            logger.error(f"Error retrieving documents: {str(e)}")
            raise
    
    def retrieve_by_metadata(self, metadata_filter: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Retrieve documents by metadata"""
        try:
            # Build where clause for metadata filtering
            where = {}
            for key, value in metadata_filter.items():
                where[f"metadata.{key}"] = value
            
            results = self.vector_store.collection.get(where=where)
            
            retrieved_docs = []
            if results['ids']:
                for doc_id, doc_text, metadata in zip(
                    results['ids'],
                    results['documents'],
                    results['metadatas']
                ):
                    retrieved_docs.append({
                        'id': doc_id,
                        'content': doc_text,
                        'metadata': metadata
                    })
            
            return retrieved_docs
        except Exception as e:
            logger.error(f"Error retrieving by metadata: {str(e)}")
            raise
    
    def retrieve_by_type(self, doc_type: str, top_k: int = TOP_K_RESULTS) -> List[Dict[str, Any]]:
        """Retrieve documents of specific type"""
        try:
            return self.retrieve_by_metadata({"type": doc_type})
        except Exception as e:
            logger.error(f"Error retrieving by type: {str(e)}")
            raise
    
    def hybrid_search(self, query: str, metadata_filter: Optional[Dict] = None, 
                     top_k: int = TOP_K_RESULTS) -> List[Dict[str, Any]]:
        """Hybrid search combining semantic and metadata filtering"""
        try:
            # Get semantic results
            semantic_results = self.retrieve(query, top_k=top_k * 2)
            
            # Apply metadata filtering if provided
            if metadata_filter:
                filtered_results = []
                for doc in semantic_results:
                    match = True
                    for key, value in metadata_filter.items():
                        if doc['metadata'].get(key) != value:
                            match = False
                            break
                    if match:
                        filtered_results.append(doc)
                semantic_results = filtered_results
            
            return semantic_results[:top_k]
        except Exception as e:
            logger.error(f"Error in hybrid search: {str(e)}")
            raise
