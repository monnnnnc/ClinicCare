from pydantic import BaseModel, EmailStr, Field, validator
from typing import List, Optional
from datetime import datetime


# Authentication Schemas
class DoctorBase(BaseModel):
    email: EmailStr
    full_name: str


class DoctorCreate(DoctorBase):
    password: str = Field(..., min_length=6)


class DoctorLogin(BaseModel):
    email: EmailStr
    password: str


class Doctor(DoctorBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None


# Diagnosis Schemas
class DiagnosisCodeBase(BaseModel):
    code: str
    description: str


class DiagnosisCode(DiagnosisCodeBase):
    id: int

    class Config:
        from_attributes = True


# Consultation Schemas
class ConsultationBase(BaseModel):
    patient_name: str = Field(..., min_length=1, max_length=200)
    patient_id: str = Field(..., min_length=1, max_length=50)
    notes: str = Field(..., min_length=1)
    diagnosis_code_ids: List[int] = Field(..., min_items=1)


class ConsultationCreate(ConsultationBase):
    consultation_date: Optional[datetime] = None

    @validator('patient_name')
    def validate_patient_name(cls, v):
        if not v.strip():
            raise ValueError('Patient name cannot be empty')
        return v.strip()

    @validator('patient_id')
    def validate_patient_id(cls, v):
        if not v.strip():
            raise ValueError('Patient ID cannot be empty')
        return v.strip()


class Consultation(ConsultationBase):
    id: int
    consultation_date: datetime
    created_at: datetime
    doctor: Doctor
    diagnosis_codes: List[DiagnosisCode]

    class Config:
        from_attributes = True


class ConsultationResponse(BaseModel):
    id: int
    patient_name: str
    patient_id: str
    consultation_date: datetime
    notes: str
    doctor_name: str
    doctor_email: str
    diagnosis_codes: List[DiagnosisCode]
    created_at: datetime

    class Config:
        from_attributes = True
