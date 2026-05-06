from fastapi import APIRouter
from services.anomaly_service import detect
from services.rca_service import run_rca

router = APIRouter()

services = ["api", "payment", "inventory"]

@router.get("/")
def analyze():
    anomaly_map = {}
    feature_map = {}

    for svc in services:
        is_anomaly, features = detect(svc)
        anomaly_map[svc] = is_anomaly
        feature_map[svc] = features

    root = run_rca(anomaly_map)

    return {
        "anomalies": anomaly_map,
        "root_cause": root,
        "features": feature_map
    }