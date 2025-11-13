# backend/main.py
from fastapi import FastAPI
from backend.api import calendly_integration

app = FastAPI(title="Calendly Appointment Scheduler")

app.include_router(calendly_integration.router, prefix="/api/calendly")

@app.get("/")
def root():
    return {"message": "Calendly Integration Backend is running "}
