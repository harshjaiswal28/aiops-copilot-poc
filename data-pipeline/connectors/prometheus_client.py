import requests

PROM_URL = "http://prometheus:9090/api/v1/query"

def get_latency(service):
    query = f'rate(http_request_duration_seconds_sum{{service="{service}"}}[1m])'

    try:
        res = requests.get(PROM_URL, params={"query": query}).json()
        value = float(res["data"]["result"][0]["value"][1])
        return value
    except:
        return 0.0