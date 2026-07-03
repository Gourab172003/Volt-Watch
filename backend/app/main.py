from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.db.base import Base
from app.db.session import engine, SessionLocal
from app.db.seed import seed_data
from app.services.simulator import run_seed_simulation

from app.api.auth import router as auth_router
from app.api.vehicles import router as vehicles_router
from app.api.dashboard import router as dashboard_router
from app.api.alerts import router as alerts_router
from app.api.maintenance import router as maintenance_router
from app.api.telemetry import router as telemetry_router
from app.api.reports import router as reports_router

app = FastAPI(title="Volt-Watch API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

@app.on_event("startup")
def startup():
    db: Session = SessionLocal()
    seed_data(db)
    run_seed_simulation(db, cycles=25)
    db.close()

@app.get("/health")
def health():
    return {"status": "ok", "service": "volt-watch-api"}

app.include_router(auth_router)
app.include_router(vehicles_router)
app.include_router(dashboard_router)
app.include_router(alerts_router)
app.include_router(maintenance_router)
app.include_router(telemetry_router)
app.include_router(reports_router)