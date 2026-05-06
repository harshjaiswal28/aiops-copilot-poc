import numpy as np
from sklearn.ensemble import IsolationForest

class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1)
        self.trained = False

    def train(self, data):
        X = np.array(data).reshape(-1, 1)
        self.model.fit(X)
        self.trained = True

    def predict(self, value):
        if not self.trained:
            return False

        pred = self.model.predict([[value]])
        return pred[0] == -1


# rolling baseline fallback
def zscore_anomaly(series, threshold=2.5):
    mean = np.mean(series)
    std = np.std(series)

    if std == 0:
        return False

    z = (series[-1] - mean) / std
    return abs(z) > threshold