from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/diagnosis", tags=["diagnosis"])


@router.get("", response_model=List[schemas.DiagnosisCode])
async def search_diagnosis_codes(
    search: str = "",
    db: Session = Depends(get_db),
    current_doctor: models.Doctor = Depends(auth.get_current_doctor)
):
    """
    Search for ICD-10 diagnosis codes
    
    - **search**: Search term for code or description (case-insensitive)
    - Returns matching diagnosis codes
    """
    try:
        if not search:
            # Return all codes if no search term
            codes = db.query(models.DiagnosisCode).limit(50).all()
        else:
            # Search in both code and description
            search_term = f"%{search}%"
            codes = db.query(models.DiagnosisCode).filter(
                (models.DiagnosisCode.code.ilike(search_term)) |
                (models.DiagnosisCode.description.ilike(search_term))
            ).limit(50).all()
        
        return codes
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error searching diagnosis codes: {str(e)}"
        )
