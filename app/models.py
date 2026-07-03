from pydantic import BaseModel, EmailStr, Field


class Appointment(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    phone: str = Field(..., min_length=10, max_length=15)
    email: EmailStr
    service: str
    date: str
    time: str