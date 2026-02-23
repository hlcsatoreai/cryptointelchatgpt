from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, Boolean
from sqlalchemy.sql import func
from .db import Base

class Asset(Base):
    __tablename__ = "assets"
    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, unique=True, index=True)
    name = Column(String, nullable=True)
    coingecko_id = Column(String, nullable=True)
    chain = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)

class Score(Base):
    __tablename__ = "scores"
    id = Column(Integer, primary_key=True, index=True)
    ts = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    symbol = Column(String, index=True)
    technical = Column(Float)
    fundamental = Column(Float)
    sentiment = Column(Float)
    onchain = Column(Float)
    total = Column(Float, index=True)
    signal = Column(String)  # BUY / WATCH / WAIT / AVOID
    reasons_json = Column(JSON)

class MarketRisk(Base):
    __tablename__ = "market_risk"
    id = Column(Integer, primary_key=True, index=True)
    ts = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    risk_level = Column(String)  # LOW/MED/HIGH
    fear_greed_value = Column(Integer, nullable=True)
    btc_dominance = Column(Float, nullable=True)
    notes = Column(JSON, nullable=True)
