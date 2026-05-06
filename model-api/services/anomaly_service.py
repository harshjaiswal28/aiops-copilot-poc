from data_pipeline.anomaly_detection.model import AnomalyDetector, zscore_anomaly
from data_pipeline.feature_extractor.features import extract_features

detectors = {}

history = {
    "api": [],
    "payment": [],
    "inventory": []
}

def detect(service):
    features = extract_features(service)
    latency = features["latency"]

    history[service].append(latency)

    if service not in detectors:
        detectors[service] = AnomalyDetector()

    detector = detectors[service]

    if len(history[service]) > 10:
        detector.train(history[service])

    ml_anomaly = detector.predict(latency)
    stat_anomaly = zscore_anomaly(history[service])

    return (ml_anomaly or stat_anomaly), features