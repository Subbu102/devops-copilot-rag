"""Test LLM Functions"""
import pytest
from app.llm.prompt_template import PromptTemplate
from app.llm.output_formatter import OutputFormatter


def test_prompt_template():
    """Test prompt templates"""
    template = PromptTemplate()
    
    # Test getting templates
    assert template.get_template('system') is not None
    assert template.get_template('rag_query') is not None
    
    # Test listing templates
    templates = template.list_templates()
    assert 'system' in templates
    assert 'rag_query' in templates


def test_format_query_template():
    """Test query template formatting"""
    template = PromptTemplate()
    
    question = "How do I deploy to Kubernetes?"
    context = "Use kubectl apply -f deployment.yaml"
    
    formatted = template.format_query_template(question, context)
    assert question in formatted
    assert context in formatted


def test_output_formatter():
    """Test output formatting"""
    query = "Test query"
    answer = "Test answer"
    sources = [
        {
            'id': 'doc1',
            'content': 'This is a source document',
            'similarity': 0.95,
            'metadata': {'type': 'kubernetes', 'title': 'Test Doc'}
        }
    ]
    
    response = OutputFormatter.format_response(query, answer, sources)
    
    assert response['query'] == query
    assert response['answer'] == answer
    assert 'sources' in response
    assert len(response['sources']) == 1
