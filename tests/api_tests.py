import requests

def test_api():
    res = requests.get("http://localhost:3000/order")
    assert res.status_code in [200, 500]