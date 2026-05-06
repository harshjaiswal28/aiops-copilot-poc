import requests

LOKI_URL = "http://loki:3100/loki/api/v1/query"

def get_error_count(service):
    query = f'count_over_time({{service="{service}"}} |= "error" [1m])'

    try:
        res = requests.get(LOKI_URL, params={"query": query}).json()
        return len(res.get("data", {}).get("result", []))
    except:
        return 0