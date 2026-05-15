"""RAG Pipeline Orchestration"""
from typing import List, Dict, Any, Optional
from app.rag.document_loader import DocumentLoader
from app.rag.chunking import DocumentChunker
from app.rag.embeddings import EmbeddingGenerator
from app.rag.vector_store import VectorStore
from app.rag.retriever import Retriever
from app.llm.llm_inference import LLMInference
from app.llm.output_formatter import OutputFormatter
from app.utils.logger import logger


class RAGPipeline:
    """Complete RAG pipeline"""
    
    def __init__(self):
        try:
            self.document_loader = DocumentLoader()
            self.chunker = DocumentChunker()
            self.embedding_generator = EmbeddingGenerator()
            self.vector_store = VectorStore()
            self.retriever = Retriever()
            self.llm_inference = LLMInference()
            self.output_formatter = OutputFormatter()
            logger.info("RAG pipeline initialized")
        except Exception as e:
            logger.error(f"Error initializing RAG pipeline: {str(e)}")
            raise
    
    def ingest_documents(self, documents: List[Dict[str, Any]]) -> List[str]:
        """Ingest documents into the RAG system"""
        try:
            logger.info(f"Ingesting {len(documents)} documents")
            
            # Chunk documents
            chunked_docs = []
            for doc in documents:
                chunks = self.chunker.chunk_by_size(doc['content'])
                for chunk in chunks:
                    chunked_docs.append({
                        'content': chunk,
                        'metadata': doc.get('metadata', {}),
                        'source': doc.get('source', '')
                    })
            
            # Generate embeddings
            docs_with_embeddings = self.embedding_generator.embed_documents(chunked_docs)
            
            # Store in vector database
            doc_ids = self.vector_store.add_documents(docs_with_embeddings)
            
            logger.info(f"Ingested and stored {len(doc_ids)} document chunks")
            return doc_ids
        except Exception as e:
            logger.error(f"Error ingesting documents: {str(e)}")
            raise
    
    def query(self, query_text: str, top_k: int = 5) -> Dict[str, Any]:
        """Execute RAG query"""
        try:
            logger.info(f"Processing query: {query_text}")
            
            # Retrieve relevant documents
            retrieved_docs = self.retriever.retrieve(query_text, top_k=top_k)
            
            if not retrieved_docs:
                logger.warning("No relevant documents retrieved")
                return {
                    'query': query_text,
                    'answer': "No relevant information found",
                    'sources': [],
                    'confidence': 0.0
                }
            
            # Prepare context from retrieved documents
            context = "\n\n".join([
                f"[Source: {doc['metadata'].get('source', 'Unknown')}]\n{doc['content']}"
                for doc in retrieved_docs
            ])
            
            # Generate answer using LLM
            answer = self.llm_inference.generate(
                query=query_text,
                context=context,
                documents=retrieved_docs
            )
            
            # Format output
            response = self.output_formatter.format_response(
                query=query_text,
                answer=answer,
                sources=retrieved_docs
            )
            
            return response
        except Exception as e:
            logger.error(f"Error processing query: {str(e)}")
            raise
    
    def load_from_directory(self, directory: str) -> List[str]:
        """Load and ingest documents from directory"""
        try:
            documents = self.document_loader.load_local_files(directory)
            if documents:
                return self.ingest_documents(documents)
            return []
        except Exception as e:
            logger.error(f"Error loading from directory: {str(e)}")
            raise
    
    def get_stats(self) -> Dict[str, Any]:
        """Get pipeline statistics"""
        return {
            'documents_indexed': self.vector_store.count_documents(),
            'embedding_model': self.embedding_generator.get_model_info(),
            'vector_store': self.vector_store.collection_name
        }
