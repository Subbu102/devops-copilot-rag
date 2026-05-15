"""Helm Chart Loader"""
from typing import List, Dict, Any
from pathlib import Path
import yaml
from app.utils.logger import logger


class HelmLoader:
    """Load and parse Helm charts"""
    
    def load_helm_charts(self, directory: str) -> List[Dict[str, Any]]:
        """Load Helm chart configuration"""
        documents = []
        
        try:
            for chart_dir in Path(directory).glob('*/'):
                if chart_dir.is_dir():
                    # Load Chart.yaml
                    chart_yaml = chart_dir / 'Chart.yaml'
                    values_yaml = chart_dir / 'values.yaml'
                    
                    if chart_yaml.exists():
                        with open(chart_yaml, 'r') as f:
                            chart_content = f.read()
                            documents.append({
                                'content': chart_content,
                                'source': str(chart_yaml),
                                'type': 'helm_chart',
                                'metadata': {
                                    'chart_name': chart_dir.name
                                }
                            })
                    
                    if values_yaml.exists():
                        with open(values_yaml, 'r') as f:
                            values_content = f.read()
                            documents.append({
                                'content': values_content,
                                'source': str(values_yaml),
                                'type': 'helm_values',
                                'metadata': {
                                    'chart_name': chart_dir.name
                                }
                            })
            
            logger.info(f"Loaded {len(documents)} Helm chart files from {directory}")
        except Exception as e:
            logger.error(f"Error loading Helm charts: {str(e)}")
        
        return documents
