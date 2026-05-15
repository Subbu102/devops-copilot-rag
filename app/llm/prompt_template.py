"""Prompt Templates for DevOps Copilot"""
from typing import Optional, Dict, Any, List
from app.utils.logger import logger


class PromptTemplate:
    """Manage prompt templates for different scenarios"""
    
    def __init__(self):
        self.templates = self._load_templates()
    
    def _load_templates(self) -> Dict[str, str]:
        """Load prompt templates"""
        return {
            'system': """You are DevOps Copilot, an expert assistant for Kubernetes, 
Terraform, Helm, and cloud infrastructure. You provide accurate, practical advice 
based on best practices and documentation. Be concise and actionable.""",
            
            'rag_query': """Answer the following question based on the provided context. 
If the context doesn't contain relevant information, say so clearly.

Question: {question}

Context:
{context}

Answer:""",
            
            'troubleshooting': """As a DevOps expert, help troubleshoot this issue:

Problem: {problem}

Context: {context}

Provide:
1. Root cause analysis
2. Immediate solutions
3. Long-term fixes
4. Prevention steps""",
            
            'code_review': """Review this {infrastructure_type} code:

Code:
{code}

Context: {context}

Provide feedback on:
1. Correctness
2. Best practices
3. Security concerns
4. Performance optimization""",
            
            'documentation': """Generate documentation for this configuration:

Configuration:
{config}

Include:
1. Overview
2. Key components
3. Usage examples
4. Troubleshooting""",
            
            'remediation': """Generate remediation steps for this incident:

Incident: {incident}

Retrieved runbooks: {context}

Provide:
1. Immediate actions
2. Investigation steps
3. Implementation plan
4. Verification steps"""
        }
    
    def get_template(self, template_name: str) -> Optional[str]:
        """Get a template by name"""
        return self.templates.get(template_name)
    
    def format_query_template(self, question: str, context: str) -> str:
        """Format RAG query template"""
        template = self.templates['rag_query']
        return template.format(question=question, context=context)
    
    def format_troubleshooting_template(self, problem: str, context: str) -> str:
        """Format troubleshooting template"""
        template = self.templates['troubleshooting']
        return template.format(problem=problem, context=context)
    
    def format_code_review_template(self, infrastructure_type: str, 
                                   code: str, context: str) -> str:
        """Format code review template"""
        template = self.templates['code_review']
        return template.format(
            infrastructure_type=infrastructure_type,
            code=code,
            context=context
        )
    
    def format_remediation_template(self, incident: str, context: str) -> str:
        """Format remediation template"""
        template = self.templates['remediation']
        return template.format(incident=incident, context=context)
    
    def get_system_prompt(self) -> str:
        """Get system prompt"""
        return self.templates['system']
    
    def add_template(self, name: str, template: str) -> None:
        """Add a custom template"""
        self.templates[name] = template
        logger.info(f"Added template: {name}")
    
    def list_templates(self) -> List[str]:
        """List available templates"""
        return list(self.templates.keys())
