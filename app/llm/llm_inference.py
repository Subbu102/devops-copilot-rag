"""LLM Inference Engine"""
from typing import Optional, Dict, Any, List
from app.llm.huggingface_client import HuggingFaceClient
from app.llm.prompt_template import PromptTemplate
from app.config.settings import settings
from app.utils.logger import logger


class LLMInference:
    """LLM Inference with prompting strategies"""
    
    def __init__(self):
        try:
            self.client = HuggingFaceClient()
            self.prompt_template = PromptTemplate()
            logger.info("LLM Inference initialized")
        except Exception as e:
            logger.error(f"Error initializing LLM Inference: {str(e)}")
            raise
    
    def generate(self, query: str, context: str, documents: Optional[List[Dict]] = None,
                max_tokens: int = settings.MAX_TOKENS,
                temperature: float = settings.TEMPERATURE) -> str:
        """Generate response using RAG context"""
        try:
            # Format prompt with RAG template
            prompt = self.prompt_template.format_query_template(query, context)
            
            # Generate response
            response = self.client.generate(
                prompt=prompt,
                max_tokens=max_tokens,
                temperature=temperature
            )
            
            logger.info(f"Generated response for query: {query[:50]}...")
            return response
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            raise
    
    def generate_troubleshooting(self, problem: str, context: str,
                                max_tokens: int = settings.MAX_TOKENS) -> str:
        """Generate troubleshooting advice"""
        try:
            prompt = self.prompt_template.format_troubleshooting_template(problem, context)
            response = self.client.generate(prompt, max_tokens=max_tokens)
            return response
        except Exception as e:
            logger.error(f"Error generating troubleshooting: {str(e)}")
            raise
    
    def generate_code_review(self, infrastructure_type: str, code: str, 
                            context: str, max_tokens: int = settings.MAX_TOKENS) -> str:
        """Generate code review feedback"""
        try:
            prompt = self.prompt_template.format_code_review_template(
                infrastructure_type, code, context
            )
            response = self.client.generate(prompt, max_tokens=max_tokens)
            return response
        except Exception as e:
            logger.error(f"Error generating code review: {str(e)}")
            raise
    
    def generate_remediation(self, incident: str, context: str,
                            max_tokens: int = settings.MAX_TOKENS) -> str:
        """Generate remediation steps"""
        try:
            prompt = self.prompt_template.format_remediation_template(incident, context)
            response = self.client.generate(prompt, max_tokens=max_tokens)
            return response
        except Exception as e:
            logger.error(f"Error generating remediation: {str(e)}")
            raise
    
    def chain_of_thought(self, query: str, context: str, 
                         steps: int = 3, max_tokens: int = settings.MAX_TOKENS) -> str:
        """Generate response using chain-of-thought prompting"""
        try:
            cot_prompt = f"""{context}

Let me think through this step by step ({steps} steps):

Question: {query}

Thinking:"""
            
            response = self.client.generate(cot_prompt, max_tokens=max_tokens)
            return response
        except Exception as e:
            logger.error(f"Error in chain-of-thought: {str(e)}")
            raise
    
    def few_shot(self, query: str, context: str, examples: List[Dict] = None,
                max_tokens: int = settings.MAX_TOKENS) -> str:
        """Generate response using few-shot prompting"""
        try:
            prompt = context + "\n\n"
            
            if examples:
                prompt += "Examples:\n"
                for i, example in enumerate(examples, 1):
                    prompt += f"{i}. Q: {example['question']}\nA: {example['answer']}\n\n"
            
            prompt += f"Question: {query}\nAnswer:"
            
            response = self.client.generate(prompt, max_tokens=max_tokens)
            return response
        except Exception as e:
            logger.error(f"Error in few-shot: {str(e)}")
            raise
