"""Distributed Tracing Configuration"""
from opentelemetry import trace, metrics
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.sdk.resources import SERVICE_NAME, Resource
from app.config.settings import settings
from app.utils.logger import logger


def setup_tracing():
    """Setup distributed tracing with Jaeger"""
    try:
        jaeger_exporter = JaegerExporter(
            agent_host_name=settings.JAEGER_HOST,
            agent_port=settings.JAEGER_PORT,
        )
        
        trace.set_tracer_provider(
            TracerProvider(
                resource=Resource.create({SERVICE_NAME: "devops-copilot"})
            )
        )
        
        trace.get_tracer_provider().add_span_processor(
            BatchSpanProcessor(jaeger_exporter)
        )
        
        logger.info("Distributed tracing configured with Jaeger")
    except Exception as e:
        logger.error(f"Error setting up tracing: {str(e)}")


def get_tracer(name: str):
    """Get tracer instance"""
    return trace.get_tracer(name)
