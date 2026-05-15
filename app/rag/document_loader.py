"""Document Loader for Various Data Sources"""
import os
from typing import List, Dict, Any, Optional
from pathlib import Path
from app.utils.logger import logger


class DocumentLoader:
    """Load documents from various sources"""
    
    def __init__(self):
        self.supported_formats = {'.md', '.txt', '.yaml', '.yml', '.json', '.py'}
    
    def load_local_files(self, directory: str) -> List[Dict[str, Any]]:
        """Load documents from local directory"""
        documents = []
        
        try:
            path = Path(directory)
            if not path.exists():
                logger.warning(f"Directory not found: {directory}")
                return documents
            
            for file_path in path.rglob('*'):
                if file_path.suffix in self.supported_formats:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        documents.append({
                            'content': content,
                            'source': str(file_path),
                            'file_type': file_path.suffix,
                            'metadata': {
                                'file_name': file_path.name,
                                'path': str(file_path)
                            }
                        })
            
            logger.info(f"Loaded {len(documents)} documents from {directory}")
        except Exception as e:
            logger.error(f"Error loading documents from {directory}: {str(e)}")
        
        return documents
    
    def load_kubernetes_configs(self, directory: str) -> List[Dict[str, Any]]:
        """Load Kubernetes YAML configurations"""
        documents = []
        
        try:
            for file_path in Path(directory).glob('*.yaml'):
                with open(file_path, 'r') as f:
                    content = f.read()
                    documents.append({
                        'content': content,
                        'source': str(file_path),
                        'doc_type': 'kubernetes',
                        'metadata': {
                            'file_name': file_path.name,
                            'config_type': 'yaml'
                        }
                    })
        except Exception as e:
            logger.error(f"Error loading Kubernetes configs: {str(e)}")
        
        return documents
    
    def load_terraform_configs(self, directory: str) -> List[Dict[str, Any]]:
        """Load Terraform configurations"""
        documents = []
        
        try:
            for file_path in Path(directory).glob('*.tf'):
                with open(file_path, 'r') as f:
                    content = f.read()
                    documents.append({
                        'content': content,
                        'source': str(file_path),
                        'doc_type': 'terraform',
                        'metadata': {
                            'file_name': file_path.name,
                            'config_type': 'hcl'
                        }
                    })
        except Exception as e:
            logger.error(f"Error loading Terraform configs: {str(e)}")
        
        return documents
    
    def load_markdown_docs(self, directory: str) -> List[Dict[str, Any]]:
        """Load Markdown documentation"""
        documents = []
        
        try:
            for file_path in Path(directory).glob('*.md'):
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    documents.append({
                        'content': content,
                        'source': str(file_path),
                        'doc_type': 'documentation',
                        'metadata': {
                            'file_name': file_path.name,
                            'format': 'markdown'
                        }
                    })
        except Exception as e:
            logger.error(f"Error loading markdown docs: {str(e)}")
        
        return documents
