"""Runbook Loader"""
from typing import List, Dict, Any
from pathlib import Path
from app.utils.logger import logger


class RunbookLoader:
    """Load and parse runbook documents"""
    
    def load_runbooks(self, directory: str) -> List[Dict[str, Any]]:
        """Load runbook documents"""
        documents = []
        
        try:
            for file_path in Path(directory).glob('*.md'):
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    title = self._extract_title(content)
                    tags = self._extract_tags(content)
                    
                    documents.append({
                        'content': content,
                        'source': str(file_path),
                        'type': 'runbook',
                        'metadata': {
                            'file_name': file_path.name,
                            'title': title,
                            'tags': tags
                        }
                    })
            
            logger.info(f"Loaded {len(documents)} runbooks from {directory}")
        except Exception as e:
            logger.error(f"Error loading runbooks: {str(e)}")
        
        return documents
    
    @staticmethod
    def _extract_title(content: str) -> str:
        """Extract title from markdown"""
        lines = content.split('\n')
        for line in lines:
            if line.startswith('# '):
                return line[2:].strip()
        return 'Unknown'
    
    @staticmethod
    def _extract_tags(content: str) -> List[str]:
        """Extract tags/keywords from content"""
        import re
        pattern = r'tags?:\s*\[(.*?)\]'
        match = re.search(pattern, content, re.IGNORECASE)
        if match:
            return [tag.strip() for tag in match.group(1).split(',')]
        return []
