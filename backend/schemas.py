from datetime import date
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class PatientCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    date_of_birth: date
    email: EmailStr
    glucose: float = Field(..., gt=0)
    haemoglobin: float = Field(..., gt=0)
    cholesterol: float = Field(..., gt=0)


class PatientUpdate(BaseModel):
    full_name: Optional[str] = Field(None, min_length=2, max_length=100)
    date_of_birth: Optional[date] = None
    email: Optional[EmailStr] = None
    glucose: Optional[float] = Field(None, gt=0)
    haemoglobin: Optional[float] = Field(None, gt=0)
    cholesterol: Optional[float] = Field(None, gt=0)
    remarks: Optional[str] = None


class PatientResponse(BaseModel):
    id: int
    full_name: str
    date_of_birth: date
    email: EmailStr
    glucose: float
    haemoglobin: float
    cholesterol: float
    remarks: Optional[str]

    class Config:
        from_attributes = True