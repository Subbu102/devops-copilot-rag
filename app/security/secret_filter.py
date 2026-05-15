"""Secret and Credential Filtering"""
import re
from typing import Dict, List, Any
from app.utils.logger import logger


class SecretFilter:
    """Filter and mask secrets from content"""
    
    def __init__(self):
        self.secret_patterns = {
            'aws_key': r'AKIA[0-9A-Z]{16}',
            'api_key': r'[A-Za-z0-9]{32,}[_-]?[A-Za-z0-9]{32,}',
            'private_key': r'-----BEGIN PRIVATE KEY-----.*?-----END PRIVATE KEY-----',
            'password': r'password\s*[:=]\s*[^\s]+',
            'token': r'(token|secret|auth)\s*[:=]\s*[^\s]+',
            'db_connection': r'(mysql|postgresql|mongodb)://[^\s]+'
        }
    
    def filter_secrets(self, text: str) -> str:
        """Remove or mask secrets in text"""
        filtered = text
        
        for secret_type, pattern in self.secret_patterns.items():
            filtered = re.sub(
                pattern,
                f"[{secret_type.upper()}_REDACTED]",
                filtered,
                flags=re.IGNORECASE | re.DOTALL
            )
        
        logger.info("Secrets filtered from text")
        return filtered
    
    def detect_secrets(self, text: str) -> Dict[str, List[str]]:
        """Detect secrets in text"""
        detected = {}
        
        for secret_type, pattern in self.secret_patterns.items():
            matches = re.findall(pattern, text, re.IGNORECASE | re.DOTALL)
            if matches:
                detected[secret_type] = matches
        
        if detected:
            logger.warning(f"Secrets detected: {list(detected.keys())}")
        
        return detected
    
    def filter_document(self, document: Dict[str, Any]) -> Dict[str, Any]:
        """Filter secrets from document"""
        filtered_doc = document.copy()
        
        if 'content' in filtered_doc:
            filtered_doc['content'] = self.filter_secrets(filtered_doc['content'])
        
        return filtered_doc
