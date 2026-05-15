"""Benchmarking Framework"""
from typing import Dict, Any, List, Callable
import time
from app.utils.logger import logger


class Benchmark:
    """Benchmark RAG system performance"""
    
    def __init__(self):
        self.results = []
    
    def run_benchmark(self, 
                     name: str,
                     function: Callable,
                     args: tuple = (),
                     kwargs: Dict[str, Any] = None,
                     iterations: int = 1) -> Dict[str, Any]:
        """Run a benchmark test"""
        try:
            if kwargs is None:
                kwargs = {}
            
            times = []
            
            for _ in range(iterations):
                start = time.time()
                result = function(*args, **kwargs)
                end = time.time()
                times.append(end - start)
            
            stats = {
                'name': name,
                'iterations': iterations,
                'total_time': sum(times),
                'avg_time': sum(times) / len(times),
                'min_time': min(times),
                'max_time': max(times),
                'result': result
            }
            
            self.results.append(stats)
            logger.info(f"Benchmark '{name}' completed: {stats['avg_time']:.4f}s avg")
            
            return stats
        except Exception as e:
            logger.error(f"Error running benchmark: {str(e)}")
            return {}
    
    def compare_benchmarks(self, benchmark_names: List[str]) -> Dict[str, Any]:
        """Compare multiple benchmarks"""
        comparisons = {}
        
        for name in benchmark_names:
            for result in self.results:
                if result['name'] == name:
                    comparisons[name] = {
                        'avg_time': result['avg_time'],
                        'total_time': result['total_time']
                    }
        
        return comparisons
    
    def get_results(self) -> List[Dict[str, Any]]:
        """Get all benchmark results"""
        return self.results
