from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

# Association table for many-to-many relationship between Consultation and DiagnosisCode
consultation_diagnosis = Table(
    'consultation_diagnosis',
    Base.metadata,
    Column('consultation_id', Integer, ForeignKey('consultations.id')),
    Column('diagnosis_code_id', Integer, ForeignKey('diagnosis_codes.id'))
)


class Doctor(Base):
    """Doctor model for authentication"""
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    consultations = relationship("Consultation", back_populates="doctor")


class DiagnosisCode(Base):
    """ICD-10 diagnosis codes"""
    __tablename__ = "diagnosis_codes"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, index=True, nullable=False)
    description = Column(Text, nullable=False)

    consultations = relationship(
        "Consultation",
        secondary=consultation_diagnosis,
        back_populates="diagnosis_codes"
    )


class Consultation(Base):
    """Patient consultation notes"""
    __tablename__ = "consultations"

    id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String, nullable=False, index=True)
    patient_id = Column(String, nullable=False, index=True)
    consultation_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    notes = Column(Text, nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    doctor = relationship("Doctor", back_populates="consultations")
    diagnosis_codes = relationship(
        "DiagnosisCode",
        secondary=consultation_diagnosis,
        back_populates="consultations"
    )
