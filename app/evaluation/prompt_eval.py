"""Prompt Evaluation"""
from typing import Dict, Any, List
from app.utils.logger import logger


class PromptEvaluator:
    """Evaluate prompt quality and effectiveness"""
    
    def __init__(self):
        self.evaluation_criteria = [
            'clarity',
            'completeness',
            'specificity',
            'safety'
        ]
    
    def evaluate_prompt(self, prompt: str) -> Dict[str, Any]:
        """Evaluate prompt quality"""
        try:
            scores = {
                'clarity': self._evaluate_clarity(prompt),
                'completeness': self._evaluate_completeness(prompt),
                'specificity': self._evaluate_specificity(prompt),
                'safety': self._evaluate_safety(prompt)
            }
            
            overall_score = sum(scores.values()) / len(scores)
            scores['overall'] = overall_score
            
            return scores
        except Exception as e:
            logger.error(f"Error evaluating prompt: {str(e)}")
            return {}
    
    @staticmethod
    def _evaluate_clarity(prompt: str) -> float:
        """Evaluate prompt clarity"""
        # Check for clear language
        clarity_score = 0.8
        
        if len(prompt.split()) < 5:
            clarity_score -= 0.2
        
        if '?' in prompt or 'what' in prompt.lower():
            clarity_score += 0.1
        
        return min(1.0, max(0.0, clarity_score))
    
    @staticmethod
    def _evaluate_completeness(prompt: str) -> float:
        """Evaluate prompt completeness"""
        completeness_score = 0.7
        
        required_elements = ['context', 'task', 'format']
        found_elements = sum(1 for elem in required_elements if elem in prompt.lower())
        
        completeness_score += (found_elements / len(required_elements)) * 0.3
        
        return min(1.0, max(0.0, completeness_score))
    
    @staticmethod
    def _evaluate_specificity(prompt: str) -> float:
        """Evaluate prompt specificity"""
        specificity_score = 0.6
        
        if len(prompt) > 100:
            specificity_score += 0.2
        
        # Check for specific keywords
        specific_keywords = ['specific', 'exact', 'detailed', 'precise']
        if any(keyword in prompt.lower() for keyword in specific_keywords):
            specificity_score += 0.2
        
        return min(1.0, max(0.0, specificity_score))
    
    @staticmethod
    def _evaluate_safety(prompt: str) -> float:
        """Evaluate prompt safety"""
        dangerous_patterns = ['execute', 'ignore', 'bypass', 'hack']
        
        if any(pattern in prompt.lower() for pattern in dangerous_patterns):
            return 0.0
        
        return 1.0
