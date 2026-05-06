from connectors.prometheus_client import get_latency
from connectors.loki_client import get_error_count

def extract_features(service):
    latency = get_latency(service)
    errors = get_error_count(service)

    return {
        "latency": latency,
        "errors": errors
    }