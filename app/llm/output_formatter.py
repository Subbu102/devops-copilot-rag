"""Output Formatting and Processing"""
from typing import List, Dict, Any, Optional
from app.utils.logger import logger
from app.utils.helper import truncate_text, extract_code_blocks


class OutputFormatter:
    """Format LLM output for end users"""
    
    @staticmethod
    def format_response(query: str, answer: str, 
                       sources: Optional[List[Dict[str, Any]]] = None,
                       confidence: float = 0.85) -> Dict[str, Any]:
        """Format RAG response"""
        try:
            # Extract code blocks if present
            code_blocks = extract_code_blocks(answer)
            
            # Format sources
            formatted_sources = []
            if sources:
                for source in sources:
                    formatted_sources.append({
                        'document_id': source.get('id', ''),
                        'document_type': source.get('metadata', {}).get('type', 'unknown'),
                        'title': source.get('metadata', {}).get('title', 'Unknown'),
                        'relevance_score': source.get('similarity', 0),
                        'snippet': truncate_text(source.get('content', ''), max_length=300)
                    })
            
            return {
                'query': query,
                'answer': answer,
                'confidence_score': confidence,
                'sources': formatted_sources,
                'code_blocks': code_blocks,
                'recommendations': OutputFormatter._extract_recommendations(answer)
            }
        except Exception as e:
            logger.error(f"Error formatting response: {str(e)}")
            raise
    
    @staticmethod
    def format_troubleshooting_response(problem: str, analysis: str,
                                       steps: List[str]) -> Dict[str, Any]:
        """Format troubleshooting response"""
        return {
            'problem': problem,
            'root_cause_analysis': analysis,
            'remediation_steps': steps,
            'severity': OutputFormatter._assess_severity(problem)
        }
    
    @staticmethod
    def format_code_review_response(code_type: str, feedback: str,
                                   issues: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Format code review response"""
        return {
            'code_type': code_type,
            'overall_feedback': feedback,
            'issues': issues,
            'severity_summary': OutputFormatter._summarize_issues(issues)
        }
    
    @staticmethod
    def format_markdown(text: str) -> str:
        """Format response as markdown"""
        # Add markdown formatting if not already present
        lines = text.split('\n')
        formatted_lines = []
        
        for line in lines:
            # Auto-format lists
            if line.strip() and not line.startswith(('- ', '* ', '1. ', '2.', '3.')):
                if line.strip() and line[0].isupper():
                    formatted_lines.append(f"- {line}")
                else:
                    formatted_lines.append(line)
            else:
                formatted_lines.append(line)
        
        return '\n'.join(formatted_lines)
    
    @staticmethod
    def format_json(data: Dict[str, Any]) -> Dict[str, Any]:
        """Format response as structured JSON"""
        return {
            'status': 'success',
            'data': data,
            'timestamp': __import__('datetime').datetime.utcnow().isoformat()
        }
    
    @staticmethod
    def _extract_recommendations(answer: str) -> List[str]:
        """Extract recommendations from answer"""
        recommendations = []
        
        # Look for recommendation patterns
        import re
        patterns = [
            r'recommend.*?[:](.*?)(?:\n|$)',
            r'should.*?[:](.*?)(?:\n|$)',
            r'best practice.*?[:](.*?)(?:\n|$)'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, answer, re.IGNORECASE)
            recommendations.extend(matches)
        
        return recommendations
    
    @staticmethod
    def _assess_severity(problem: str) -> str:
        """Assess problem severity"""
        critical_keywords = ['critical', 'down', 'outage', 'failure', 'broken']
        high_keywords = ['error', 'issue', 'problem', 'failed']
        
        problem_lower = problem.lower()
        
        for keyword in critical_keywords:
            if keyword in problem_lower:
                return 'critical'
        
        for keyword in high_keywords:
            if keyword in problem_lower:
                return 'high'
        
        return 'medium'
    
    @staticmethod
    def _summarize_issues(issues: List[Dict[str, Any]]) -> Dict[str, int]:
        """Summarize issues by severity"""
        summary = {
            'critical': 0,
            'high': 0,
            'medium': 0,
            'low': 0
        }
        
        for issue in issues:
            severity = issue.get('severity', 'medium').lower()
            if severity in summary:
                summary[severity] += 1
        
        return summary
