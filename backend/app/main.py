from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from .database import get_db
from . import models, schemas, auth
from .routers import diagnosis, consultation

app = FastAPI(
    title="ClinicCare Mini EMR",
    description="A minimal Electronic Medical Records system for managing patient consultations",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(diagnosis.router)
app.include_router(consultation.router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to ClinicCare Mini EMR API",
        "docs": "/docs",
        "version": "1.0.0"
    }


@app.post("/auth/register", response_model=schemas.Doctor, status_code=status.HTTP_201_CREATED)
async def register_doctor(doctor: schemas.DoctorCreate, db: Session = Depends(get_db)):
    """
    Register a new doctor
    
    - **email**: Doctor's email address
    - **full_name**: Doctor's full name
    - **password**: Password (minimum 6 characters)
    """
    # Check if doctor already exists
    db_doctor = db.query(models.Doctor).filter(models.Doctor.email == doctor.email).first()
    if db_doctor:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new doctor
    hashed_password = auth.get_password_hash(doctor.password)
    db_doctor = models.Doctor(
        email=doctor.email,
        full_name=doctor.full_name,
        hashed_password=hashed_password
    )
    db.add(db_doctor)
    db.commit()
    db.refresh(db_doctor)
    return db_doctor


@app.post("/auth/login", response_model=schemas.Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    Login to get access token
    
    - **username**: Doctor's email address
    - **password**: Doctor's password
    """
    doctor = auth.authenticate_doctor(db, form_data.username, form_data.password)
    if not doctor:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": doctor.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/auth/me", response_model=schemas.Doctor)
async def get_current_doctor_info(
    current_doctor: models.Doctor = Depends(auth.get_current_doctor)
):
    """Get current authenticated doctor's information"""
    return current_doctor
