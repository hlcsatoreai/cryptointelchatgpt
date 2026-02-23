from pydantic import BaseModel
from typing import Any, Dict, Optional
from datetime import datetime

class ScoreOut(BaseModel):
    ts: datetime
    symbol: str
    total: float
    signal: str
    technical: float
    fundamental: float
    sentiment: float
    onchain: float
    reasons_json: Dict[str, Any]

    class Config:
        from_attributes = True

class MarketRiskOut(BaseModel):
    ts: datetime
    risk_level: str
    fear_greed_value: Optional[int] = None
    btc_dominance: Optional[float] = None
    notes: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True
