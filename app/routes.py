from fastapi import APIRouter
from app.models import Appointment
from app.appointment import save_appointment, get_all_appointments

router = APIRouter()


@router.post("/book")
def book_appointment(appointment: Appointment):

    save_appointment(appointment.model_dump())

    return {
        "success": True,
        "message": "Appointment booked successfully.",
        "appointment": appointment
    }


@router.get("/appointments")
def get_appointments():

    return {
        "count": len(get_all_appointments()),
        "appointments": get_all_appointments()
    }