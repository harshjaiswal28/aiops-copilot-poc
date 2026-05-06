from data_pipeline.rca_engine.rca import RCAEngine
from data_pipeline.connectors.jaeger_client import get_traces

rca_engine = RCAEngine()

def run_rca(anomaly_map):
    root = rca_engine.find_root_cause(anomaly_map)

    traces = get_traces(root)

    return {
        "root_service": root,
        "trace_sample_count": len(traces)
    }