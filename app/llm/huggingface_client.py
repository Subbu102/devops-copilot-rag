"""HuggingFace LLM Client"""
from typing import Optional, Dict, Any, List
from huggingface_hub import InferenceClient
from app.config.settings import settings
from app.utils.logger import logger


class HuggingFaceClient:
    """Interface to HuggingFace models"""
    
    def __init__(self, model_name: Optional[str] = None, api_key: Optional[str] = None):
        try:
            self.model_name = model_name or settings.HF_MODEL_NAME
            self.api_key = api_key or settings.HF_API_KEY
            
            if not self.api_key:
                logger.warning("HuggingFace API key not set")
            
            self.client = InferenceClient(
                model=self.model_name,
                token=self.api_key
            )
            
            logger.info(f"Initialized HuggingFace client with model: {self.model_name}")
        except Exception as e:
            logger.error(f"Error initializing HuggingFace client: {str(e)}")
            raise
    
    def generate(self, prompt: str, max_tokens: int = 512, 
                temperature: float = 0.7, top_p: float = 0.9) -> str:
        """Generate text using HuggingFace model"""
        try:
            response = self.client.text_generation(
                prompt,
                max_new_tokens=max_tokens,
                temperature=temperature,
                top_p=top_p,
                details=False
            )
            
            return response
        except Exception as e:
            logger.error(f"Error generating text: {str(e)}")
            raise
    
    def summarize(self, text: str, max_length: int = 150) -> str:
        """Summarize text"""
        try:
            response = self.client.summarization(
                text,
                max_length=max_length,
                min_length=50
            )
            
            return response[0]['summary_text']
        except Exception as e:
            logger.error(f"Error summarizing text: {str(e)}")
            raise
    
    def chat(self, messages: List[Dict[str, str]]) -> str:
        """Chat-based interaction"""
        try:
            # Prepare chat prompt
            chat_prompt = ""
            for msg in messages:
                role = msg['role'].upper()
                content = msg['content']
                chat_prompt += f"{role}: {content}\n"
            
            chat_prompt += "ASSISTANT:"
            
            response = self.generate(chat_prompt, max_tokens=512)
            return response.strip()
        except Exception as e:
            logger.error(f"Error in chat interaction: {str(e)}")
            raise
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get model information"""
        return {
            'model_name': self.model_name,
            'provider': 'HuggingFace'
        }
