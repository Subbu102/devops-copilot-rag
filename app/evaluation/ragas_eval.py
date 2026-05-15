"""RAGAS Evaluation Framework"""
from typing import Dict, Any, List
from app.utils.logger import logger


class RAGASEvaluator:
    """Evaluate RAG system using RAGAS metrics"""
    
    def __init__(self):
        try:
            from ragas import evaluate
            from ragas.metrics import (
                faithfulness,
                answer_relevancy,
                context_relevancy,
                context_precision
            )
            
            self.evaluate = evaluate
            self.metrics = {
                'faithfulness': faithfulness,
                'answer_relevancy': answer_relevancy,
                'context_relevancy': context_relevancy,
                'context_precision': context_precision
            }
            
            logger.info("RAGAS Evaluator initialized")
        except Exception as e:
            logger.error(f"Error initializing RAGAS evaluator: {str(e)}")
            raise
    
    def evaluate_response(self, 
                         question: str,
                         answer: str,
                         context: List[str]) -> Dict[str, float]:
        """Evaluate RAG response using RAGAS metrics"""
        try:
            # Create evaluation dataset
            eval_dataset = {
                'question': [question],
                'answer': [answer],
                'contexts': [context]
            }
            
            # Run evaluation
            results = self.evaluate(eval_dataset, metrics=list(self.metrics.values()))
            
            # Extract scores
            scores = {
                'faithfulness': results['faithfulness'].item(),
                'answer_relevancy': results['answer_relevancy'].item(),
                'context_relevancy': results['context_relevancy'].item(),
                'context_precision': results['context_precision'].item()
            }
            
            return scores
        except Exception as e:
            logger.error(f"Error evaluating response: {str(e)}")
            return {}
    
    def batch_evaluate(self, 
                      questions: List[str],
                      answers: List[str],
                      contexts: List[List[str]]) -> List[Dict[str, float]]:
        """Batch evaluate multiple responses"""
        try:
            eval_dataset = {
                'question': questions,
                'answer': answers,
                'contexts': contexts
            }
            
            results = self.evaluate(eval_dataset, metrics=list(self.metrics.values()))
            
            return results
        except Exception as e:
            logger.error(f"Error in batch evaluation: {str(e)}")
            return []
