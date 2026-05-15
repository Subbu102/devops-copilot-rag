"""MLflow Model Tracking"""
import mlflow
from typing import Dict, Any, List
from app.config.settings import settings
from app.utils.logger import logger


class MLFlowTracker:
    """Track experiments and model metrics with MLflow"""
    
    def __init__(self, experiment_name: str = settings.MLFLOW_EXPERIMENT_NAME):
        try:
            mlflow.set_tracking_uri(settings.MLFLOW_TRACKING_URI)
            mlflow.set_experiment(experiment_name)
            self.experiment_name = experiment_name
            logger.info(f"MLflow tracker initialized for experiment: {experiment_name}")
        except Exception as e:
            logger.error(f"Error initializing MLflow tracker: {str(e)}")
            raise
    
    def start_run(self, run_name: str = None):
        """Start a new MLflow run"""
        mlflow.start_run(run_name=run_name)
    
    def end_run(self):
        """End current MLflow run"""
        mlflow.end_run()
    
    def log_metrics(self, metrics: Dict[str, float], step: int = None):
        """Log metrics to MLflow"""
        for key, value in metrics.items():
            mlflow.log_metric(key, value, step=step)
    
    def log_params(self, params: Dict[str, Any]):
        """Log parameters to MLflow"""
        for key, value in params.items():
            mlflow.log_param(key, value)
    
    def log_artifacts(self, local_dir: str, artifact_path: str = None):
        """Log artifacts to MLflow"""
        mlflow.log_artifacts(local_dir, artifact_path)
    
    def log_model(self, model, artifact_path: str):
        """Log model to MLflow"""
        mlflow.log_model(model, artifact_path)
    
    def get_best_run(self) -> Dict[str, Any]:
        """Get best run from experiment"""
        client = mlflow.tracking.MlflowClient()
        experiment = client.get_experiment_by_name(self.experiment_name)
        
        if not experiment:
            logger.warning(f"Experiment not found: {self.experiment_name}")
            return {}
        
        runs = client.search_runs(
            experiment_ids=[experiment.experiment_id],
            order_by=["metrics.accuracy DESC"]
        )
        
        if runs:
            return runs[0].to_dictionary()
        return {}
