"""Terraform Configuration Loader"""
from typing import List, Dict, Any
from pathlib import Path
from app.utils.logger import logger


class TerraformLoader:
    """Load and parse Terraform configurations"""
    
    def load_tf_files(self, directory: str) -> List[Dict[str, Any]]:
        """Load Terraform .tf files"""
        documents = []
        
        try:
            for file_path in Path(directory).glob('*.tf'):
                with open(file_path, 'r') as f:
                    content = f.read()
                    documents.append({
                        'content': content,
                        'source': str(file_path),
                        'type': 'terraform',
                        'metadata': {
                            'file_name': file_path.name,
                            'terraform_version': self._extract_version(content)
                        }
                    })
            
            logger.info(f"Loaded {len(documents)} Terraform files from {directory}")
        except Exception as e:
            logger.error(f"Error loading Terraform files: {str(e)}")
        
        return documents
    
    @staticmethod
    def _extract_version(content: str) -> str:
        """Extract Terraform version requirement"""
        import re
        pattern = r'terraform\s*{\s*required_version\s*=\s*"([^"]+)"'
        match = re.search(pattern, content)
        return match.group(1) if match else 'unknown'
