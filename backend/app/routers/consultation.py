from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from .. import models, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/consultation", tags=["consultation"])


@router.post("", response_model=schemas.ConsultationResponse, status_code=status.HTTP_201_CREATED)
async def create_consultation(
    consultation: schemas.ConsultationCreate,
    db: Session = Depends(get_db),
    current_doctor: models.Doctor = Depends(auth.get_current_doctor)
):
    """
    Create a new consultation note
    
    - **patient_name**: Patient's full name
    - **patient_id**: Patient's ID number
    - **notes**: Consultation notes
    - **diagnosis_code_ids**: List of diagnosis code IDs
    - **consultation_date**: Date of consultation (optional, defaults to now)
    """
    try:
        # Validate diagnosis codes exist
        diagnosis_codes = db.query(models.DiagnosisCode).filter(
            models.DiagnosisCode.id.in_(consultation.diagnosis_code_ids)
        ).all()
        
        if len(diagnosis_codes) != len(consultation.diagnosis_code_ids):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="One or more diagnosis codes not found"
            )
        
        # Create consultation
        db_consultation = models.Consultation(
            patient_name=consultation.patient_name,
            patient_id=consultation.patient_id,
            notes=consultation.notes,
            consultation_date=consultation.consultation_date or datetime.utcnow(),
            doctor_id=current_doctor.id,
            diagnosis_codes=diagnosis_codes
        )
        
        db.add(db_consultation)
        db.commit()
        db.refresh(db_consultation)
        
        # Format response
        return schemas.ConsultationResponse(
            id=db_consultation.id,
            patient_name=db_consultation.patient_name,
            patient_id=db_consultation.patient_id,
            consultation_date=db_consultation.consultation_date,
            notes=db_consultation.notes,
            doctor_name=current_doctor.full_name,
            doctor_email=current_doctor.email,
            diagnosis_codes=db_consultation.diagnosis_codes,
            created_at=db_consultation.created_at
        )
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating consultation: {str(e)}"
        )


@router.get("", response_model=List[schemas.ConsultationResponse])
async def get_consultations(
    skip: int = 0,
    limit: int = 100,
    patient_id: str = None,
    db: Session = Depends(get_db),
    current_doctor: models.Doctor = Depends(auth.get_current_doctor)
):
    """
    List all consultation notes
    
    - **skip**: Number of records to skip (pagination)
    - **limit**: Maximum number of records to return
    - **patient_id**: Filter by patient ID (optional)
    """
    try:
        query = db.query(models.Consultation)
        
        if patient_id:
            query = query.filter(models.Consultation.patient_id == patient_id)
        
        consultations = query.order_by(
            models.Consultation.consultation_date.desc()
        ).offset(skip).limit(limit).all()
        
        # Format response
        result = []
        for consultation in consultations:
            result.append(schemas.ConsultationResponse(
                id=consultation.id,
                patient_name=consultation.patient_name,
                patient_id=consultation.patient_id,
                consultation_date=consultation.consultation_date,
                notes=consultation.notes,
                doctor_name=consultation.doctor.full_name,
                doctor_email=consultation.doctor.email,
                diagnosis_codes=consultation.diagnosis_codes,
                created_at=consultation.created_at
            ))
        
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving consultations: {str(e)}"
        )
