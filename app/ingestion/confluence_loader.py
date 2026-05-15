"""Confluence Loader"""
from typing import List, Dict, Any, Optional
from app.utils.logger import logger


class ConfluenceLoader:
    """Load documents from Confluence"""
    
    def __init__(self, base_url: str, username: str, api_token: str):
        """Initialize Confluence client"""
        try:
            from atlassian import Confluence
            self.client = Confluence(
                url=base_url,
                username=username,
                password=api_token
            )
            logger.info(f"Connected to Confluence: {base_url}")
        except Exception as e:
            logger.error(f"Error initializing Confluence client: {str(e)}")
            raise
    
    def load_page(self, page_id: str) -> Optional[Dict[str, Any]]:
        """Load a specific Confluence page"""
        try:
            page = self.client.get_page_by_id(page_id, expand='body.storage')
            
            return {
                'content': page['body']['storage']['value'],
                'source': f"confluence:{page_id}",
                'type': 'confluence',
                'metadata': {
                    'title': page['title'],
                    'page_id': page_id,
                    'space': page.get('space', {}).get('name', 'Unknown')
                }
            }
        except Exception as e:
            logger.error(f"Error loading Confluence page: {str(e)}")
            return None
    
    def load_space(self, space_key: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Load all pages from a Confluence space"""
        documents = []
        
        try:
            pages = self.client.get_all_pages_from_space(
                space_key,
                limit=limit
            )
            
            for page in pages:
                doc = self.load_page(page['id'])
                if doc:
                    documents.append(doc)
            
            logger.info(f"Loaded {len(documents)} pages from Confluence space {space_key}")
        except Exception as e:
            logger.error(f"Error loading Confluence space: {str(e)}")
        
        return documents
