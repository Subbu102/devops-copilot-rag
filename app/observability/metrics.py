"""Metrics and Observability"""
from typing import Dict, Any
from prometheus_client import Counter, Histogram, Gauge
import time
from app.utils.logger import logger


# Define Prometheus metrics
query_counter = Counter(
    'devops_copilot_queries_total',
    'Total number of queries',
    ['status']
)

query_duration = Histogram(
    'devops_copilot_query_duration_seconds',
    'Query processing duration in seconds'
)

documents_indexed = Gauge(
    'devops_copilot_documents_indexed',
    'Number of documents indexed'
)

cache_hits = Counter(
    'devops_copilot_cache_hits_total',
    'Total cache hits'
)

cache_misses = Counter(
    'devops_copilot_cache_misses_total',
    'Total cache misses'
)


class Metrics:
    """Track and collect metrics"""
    
    def __init__(self):
        self.start_time = None
    
    def start_query_timer(self):
        """Start query timing"""
        self.start_time = time.time()
    
    def end_query_timer(self, status: str = 'success'):
        """End query timing and record metric"""
        if self.start_time:
            duration = time.time() - self.start_time
            query_duration.observe(duration)
            query_counter.labels(status=status).inc()
    
    def record_cache_hit(self):
        """Record cache hit"""
        cache_hits.inc()
    
    def record_cache_miss(self):
        """Record cache miss"""
        cache_misses.inc()
    
    def set_documents_indexed(self, count: int):
        """Set number of indexed documents"""
        documents_indexed.set(count)
    
    @staticmethod
    def get_metrics() -> Dict[str, Any]:
        """Get current metrics"""
        return {
            'queries_total': query_counter._value.get(),
            'cache_hit_rate': cache_hits._value.get() / (cache_hits._value.get() + cache_misses._value.get()) if (cache_hits._value.get() + cache_misses._value.get()) > 0 else 0,
            'documents_indexed': documents_indexed._value.get()
        }
