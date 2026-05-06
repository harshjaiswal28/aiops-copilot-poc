import requests

JAEGER_URL = "http://jaeger:16686/api/traces"

def get_traces(service):
    try:
        params = {"service": service, "limit": 5}
        res = requests.get(JAEGER_URL, params=params).json()
        return res.get("data", [])
    except:
        return []