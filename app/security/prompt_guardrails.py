"""Prompt Guardrails and Injection Prevention"""
from typing import Dict, Any
import re
from app.utils.logger import logger


class PromptGuardrails:
    """Prevent prompt injection and enforce safety guidelines"""
    
    def __init__(self):
        self.dangerous_patterns = [
            r'ignore.*instructions',
            r'forget.*previous',
            r'execute.*code',
            r'sql.*injection',
            r'../.*',
            r'script.*src'
        ]
    
    def validate_prompt(self, prompt: str) -> tuple[bool, str]:
        """Validate prompt for dangerous patterns"""
        prompt_lower = prompt.lower()
        
        for pattern in self.dangerous_patterns:
            if re.search(pattern, prompt_lower):
                logger.warning(f"Dangerous pattern detected: {pattern}")
                return False, f"Prompt contains potentially dangerous pattern: {pattern}"
        
        # Check prompt length
        if len(prompt) > 10000:
            return False, "Prompt exceeds maximum length"
        
        return True, "Prompt is valid"
    
    def sanitize_prompt(self, prompt: str) -> str:
        """Remove potentially dangerous content from prompt"""
        sanitized = prompt
        
        # Remove SQL commands
        sanitized = re.sub(r'(DROP|DELETE|INSERT|UPDATE)\s+', '', sanitized, flags=re.IGNORECASE)
        
        # Remove shell commands
        sanitized = re.sub(r'(;|&&|\|\|)\s*', ' ', sanitized)
        
        return sanitized
    
    def enforce_context_boundaries(self, context: str, user_prompt: str) -> str:
        """Ensure user prompt doesn't override system context"""
        # Add boundary markers
        bounded_prompt = f"""
[SYSTEM CONTEXT START]
{context}
[SYSTEM CONTEXT END]

[USER QUERY START]
{user_prompt}
[USER QUERY END]

Answer based only on the system context provided.
"""
        return bounded_prompt
