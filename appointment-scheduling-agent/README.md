#  Medical Appointment Scheduling Agent – Calendly Integration (Mock)

##  Overview
This project implements the **Calendly Integration** feature of the *Medical Appointment Scheduling Agent*.

The backend is built using **FastAPI (Python 3.10+)** and provides endpoints to:
- Fetch available doctor appointment slots
- Book a new appointment
- Simulate a Calendly-like scheduling system using mock JSON data

This submission focuses **only on Calendly Integration** (Task 1) as per the assessment instructions.

---

##  Tech Stack
- **Backend:** FastAPI (Python 3.10+)
- **Mock Data:** Local JSON file (`doctor_schedule.json`)
- **Testing:** Postman / curl


---

##  Project Structure

appointment-scheduling-agent/
├── backend/
│ ├── main.py
│ ├── api/
│ │ └── calendly_integration.py
│ └── models/
│ └── schemas.py
├── data/
│ └── doctor_schedule.json
├── requirements.txt
└── README.md

##  Setup Instructions

### 1. Clone the Repository

git clone https://github.com/LostSp/Appointment-Scheduling-Agent.git
cd appointment-scheduling-agent
2. Create Virtual Environment

python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate

3. Install Dependencies
pip install -r requirements.txt

4. Run FastAPI Server
uvicorn backend.main:app --reload

5. Access in Browser
http://127.0.0.1:8000/

API Endpoints
 Get Available Slots

Endpoint:

GET /api/calendly/availability?appointment_type=consultation&date=2025-11-14


Response:

{
  "date": "2025-11-14",
  "available_slots": [
    {"start_time": "09:00", "end_time": "09:30", "available": false},
    {"start_time": "10:00", "end_time": "10:30", "available": true},
    {"start_time": "11:00", "end_time": "11:30", "available": true}
  ]
}

Book an Appointment

Endpoint:

POST /api/calendly/book


Request Body:

{
  "appointment_type": "consultation",
  "date": "2025-11-14",
  "start_time": "10:00",
  "patient": {
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1-555-0100"
  },
  "reason": "Annual checkup"
}


Response:

{
  "booking_id": "APPT-2025-001",
  "status": "confirmed",
  "confirmation_code": "ABC123",
  "details": {
    "date": "2025-11-14",
    "start_time": "10:00",
    "patient": "John Doe"
  }
}


Testing with Postman

Run the backend (uvicorn backend.main:app --reload)

Open Postman

Hit:

GET http://127.0.0.1:8000/api/calendly/availability?appointment_type=consultation&date=2025-11-14

POST http://127.0.0.1:8000/api/calendly/book with JSON body.
