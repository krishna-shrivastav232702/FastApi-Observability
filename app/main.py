import logging
import uvicorn
import random
import time
from fastapi import FastAPI
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry import trace
from prometheus_fastapi_instrumentator import Instrumentator
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.instrumentation.logging import LoggingInstrumentor



logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

resource = Resource.create({"service.name": "fastapi-service"})
trace.set_tracer_provider(TracerProvider(resource=resource))
tracer = trace.get_tracer(__name__)

otlp_exporter = OTLPSpanExporter(endpoint="http://tempo:4317", insecure=True)
span_processor = BatchSpanProcessor(otlp_exporter)
trace.get_tracer_provider().add_span_processor(span_processor)

app = FastAPI()
Instrumentator().instrument(app).expose(app)

FastAPIInstrumentor().instrument_app(app)
LoggingInstrumentor().instrument()


@app.get("/")
async def root():
    logger.info("root endpoint called")
    return {"message":"Observability with FastAPI Demo"}

@app.get("/trace")
async def hello():
    latency = random.uniform(0.1,0.5)
    time.sleep(latency)
    logger.info(f"Trace endpoint called with latency {latency:.2f}s latency")
    with tracer.start_as_current_span("trace_processing") as span:
        span.set_attribute("latency",latency)
        span.set_attribute("endpoint","trace")
        return {
            "message":"Trace",
            "latency":f"{latency:.2f}s"
        }



@app.get("/health")
async def health():
    logger.info("Health check endpoint called")
    return {"status":"healthy"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


