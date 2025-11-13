# backend/models/schemas.py
from pydantic import BaseModel, EmailStr
from typing import List, Optional

class Patient(BaseModel):
    name: str
    email: EmailStr
    phone: str

class BookingRequest(BaseModel):
    appointment_type: str  # e.g., consultation, followup, physical
    date: str              # YYYY-MM-DD
    start_time: str        # HH:MM
    patient: Patient
    reason: Optional[str] = None

class BookingResponse(BaseModel):
    booking_id: str
    status: str
    confirmation_code: str
    details: dict
