"""PII (Personally Identifiable Information) Masking"""
import re
from typing import Dict, Any
from app.config.constants import PII_PATTERNS
from app.utils.logger import logger


class PIIMasking:
    """Mask sensitive information in text"""
    
    def __init__(self):
        self.patterns = PII_PATTERNS
    
    def mask_pii(self, text: str) -> str:
        """Mask all PII in text"""
        masked_text = text
        
        for pii_type, pattern in self.patterns.items():
            masked_text = re.sub(
                pattern,
                f"[{pii_type.upper()}]",
                masked_text,
                flags=re.IGNORECASE
            )
        
        logger.info("PII masked in text")
        return masked_text
    
    def mask_document(self, document: Dict[str, Any]) -> Dict[str, Any]:
        """Mask PII in a document"""
        masked_doc = document.copy()
        
        if 'content' in masked_doc:
            masked_doc['content'] = self.mask_pii(masked_doc['content'])
        
        return masked_doc
    
    def detect_pii(self, text: str) -> Dict[str, list]:
        """Detect PII types in text"""
        found_pii = {}
        
        for pii_type, pattern in self.patterns.items():
            matches = re.findall(pattern, text)
            if matches:
                found_pii[pii_type] = matches
        
        return found_pii
