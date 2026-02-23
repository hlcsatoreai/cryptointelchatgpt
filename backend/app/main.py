from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .db import Base, engine, SessionLocal
from .models import Score, MarketRisk
from .schemas import ScoreOut, MarketRiskOut
from .jobs.scheduler import start_scheduler

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Crypto Intelligence PRO")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def on_startup():
    start_scheduler()

@app.get("/api/top", response_model=list[ScoreOut])
def get_top(db: Session = Depends(get_db)):
    return db.query(Score).order_by(Score.ts.desc(), Score.total.desc()).limit(10).all()

@app.get("/api/picks", response_model=list[ScoreOut])
def get_picks(db: Session = Depends(get_db)):
    rows = db.query(Score).order_by(Score.ts.desc(), Score.total.desc()).limit(20).all()
    picks = [r for r in rows if r.signal in ("BUY", "WATCH")]
    return picks[:4]

@app.get("/api/risk", response_model=MarketRiskOut | None)
def get_risk(db: Session = Depends(get_db)):
    return db.query(MarketRisk).order_by(MarketRisk.ts.desc()).first()
