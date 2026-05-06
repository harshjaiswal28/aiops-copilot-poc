from pydantic import BaseModel
from typing import Dict

class AnalysisResponse(BaseModel):
    anomalies: Dict[str, bool]
    root_cause: str
    features: Dict