"""Kubernetes Configuration Loader"""
from typing import List, Dict, Any
from pathlib import Path
import yaml
from app.utils.logger import logger


class KubernetesLoader:
    """Load and parse Kubernetes configurations"""
    
    def load_yaml_configs(self, directory: str) -> List[Dict[str, Any]]:
        """Load Kubernetes YAML configurations"""
        documents = []
        
        try:
            for file_path in Path(directory).glob('*.yaml'):
                with open(file_path, 'r') as f:
                    content = f.read()
                    try:
                        parsed = yaml.safe_load(content)
                    except:
                        parsed = None
                    
                    documents.append({
                        'content': content,
                        'source': str(file_path),
                        'type': 'kubernetes',
                        'parsed': parsed,
                        'metadata': {
                            'file_name': file_path.name,
                            'kind': parsed.get('kind', 'Unknown') if parsed else 'Unknown'
                        }
                    })
            
            logger.info(f"Loaded {len(documents)} Kubernetes manifests from {directory}")
        except Exception as e:
            logger.error(f"Error loading Kubernetes manifests: {str(e)}")
        
        return documents
