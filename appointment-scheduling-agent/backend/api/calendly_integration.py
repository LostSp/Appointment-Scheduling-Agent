# backend/api/calendly_integration.py
from fastapi import APIRouter, HTTPException
from datetime import datetime, timedelta
import json, uuid, pathlib

router = APIRouter()

# Load doctor schedule
DATA_PATH = pathlib.Path(__file__).parent.parent.parent / "data" / "doctor_schedule.json"

def load_schedule():
    try:
        return json.loads(DATA_PATH.read_text())
    except FileNotFoundError:
        return {"working_hours": {}, "booked": {}}

def save_schedule(data):
    DATA_PATH.write_text(json.dumps(data, indent=2))

# Helper to generate time slots (9:00–17:00, 30 min)
def generate_slots(start="09:00", end="17:00"):
    slots = []
    fmt = "%H:%M"
    start_time = datetime.strptime(start, fmt)
    end_time = datetime.strptime(end, fmt)
    while start_time + timedelta(minutes=30) <= end_time:
        slots.append({
            "start_time": start_time.strftime(fmt),
            "end_time": (start_time + timedelta(minutes=30)).strftime(fmt)
        })
        start_time += timedelta(minutes=30)
    return slots


#  GET available slots
@router.get("/availability")
def get_availability(appointment_type: str, date: str):
    data = load_schedule()
    booked = data.get("booked", {}).get(date, [])
    all_slots = generate_slots()

    # Mark availability
    available_slots = []
    for s in all_slots:
        is_booked = any(b["start_time"] == s["start_time"] for b in booked)
        s["available"] = not is_booked
        available_slots.append(s)

    return {"date": date, "available_slots": available_slots}


#  POST book appointment
@router.post("/book")
def book_appointment(body: dict):
    data = load_schedule()
    date = body.get("date")
    start_time = body.get("start_time")

    # Check if already booked
    booked_today = data.get("booked", {}).get(date, [])
    if any(b["start_time"] == start_time for b in booked_today):
        raise HTTPException(status_code=400, detail="Slot already booked")

    # Save new booking
    booking_id = "APPT-" + uuid.uuid4().hex[:8]
    confirmation_code = uuid.uuid4().hex[:6].upper()
    new_booking = {
        "start_time": start_time,
        "end_time": (datetime.strptime(start_time, "%H:%M") + timedelta(minutes=30)).strftime("%H:%M"),
        "appointment_type": body.get("appointment_type"),
        "patient": body.get("patient"),
        "reason": body.get("reason"),
        "booking_id": booking_id
    }

    data.setdefault("booked", {}).setdefault(date, []).append(new_booking)
    save_schedule(data)

    return {
        "booking_id": booking_id,
        "status": "confirmed",
        "confirmation_code": confirmation_code,
        "details": new_booking
    }
