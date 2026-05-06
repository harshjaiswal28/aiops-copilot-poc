import requests

def test_model_api():
    res = requests.get("http://localhost:8000/analyze")
    assert res.status_code == 200

    data = res.json()
    assert "root_cause" in data