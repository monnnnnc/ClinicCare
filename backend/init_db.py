"""
Initialize the database with ICD-10 codes and create a default doctor account
"""
from app.database import engine, SessionLocal
from app import models
from app.auth import get_password_hash

# 100 ICD-10 codes from various categories
ICD10_CODES = [
    # Infectious diseases (A00-B99)
    ("A00.0", "Cholera due to Vibrio cholerae 01, biovar cholerae"),
    ("A01.0", "Typhoid fever"),
    ("A02.0", "Salmonella enteritis"),
    ("A09", "Infectious gastroenteritis and colitis, unspecified"),
    ("A15.0", "Tuberculosis of lung"),
    ("A16.2", "Tuberculosis of lung, without mention of bacteriological or histological confirmation"),
    ("A41.9", "Sepsis, unspecified organism"),
    ("A49.9", "Bacterial infection, unspecified"),
    ("B00.9", "Herpesviral infection, unspecified"),
    ("B34.9", "Viral infection, unspecified"),
    
    # Neoplasms (C00-D49)
    ("C34.90", "Malignant neoplasm of unspecified part of unspecified bronchus or lung"),
    ("C50.919", "Malignant neoplasm of unspecified site of unspecified female breast"),
    ("C61", "Malignant neoplasm of prostate"),
    ("C79.9", "Secondary malignant neoplasm of unspecified site"),
    ("D12.6", "Benign neoplasm of colon, unspecified"),
    ("D22.9", "Melanocytic nevi, unspecified"),
    
    # Blood diseases (D50-D89)
    ("D50.0", "Iron deficiency anemia secondary to blood loss (chronic)"),
    ("D50.9", "Iron deficiency anemia, unspecified"),
    ("D64.9", "Anemia, unspecified"),
    ("D68.9", "Coagulation defect, unspecified"),
    
    # Endocrine diseases (E00-E89)
    ("E10.9", "Type 1 diabetes mellitus without complications"),
    ("E11.9", "Type 2 diabetes mellitus without complications"),
    ("E11.65", "Type 2 diabetes mellitus with hyperglycemia"),
    ("E66.9", "Obesity, unspecified"),
    ("E78.5", "Hyperlipidemia, unspecified"),
    ("E03.9", "Hypothyroidism, unspecified"),
    ("E05.90", "Thyrotoxicosis, unspecified without thyrotoxic crisis"),
    
    # Mental and behavioral disorders (F01-F99)
    ("F10.20", "Alcohol dependence, uncomplicated"),
    ("F17.210", "Nicotine dependence, cigarettes, uncomplicated"),
    ("F31.9", "Bipolar disorder, unspecified"),
    ("F32.9", "Major depressive disorder, single episode, unspecified"),
    ("F33.0", "Major depressive disorder, recurrent, mild"),
    ("F33.1", "Major depressive disorder, recurrent, moderate"),
    ("F41.0", "Panic disorder [episodic paroxysmal anxiety]"),
    ("F41.1", "Generalized anxiety disorder"),
    ("F43.10", "Post-traumatic stress disorder, unspecified"),
    
    # Nervous system (G00-G99)
    ("G43.909", "Migraine, unspecified, not intractable, without status migrainosus"),
    ("G44.1", "Vascular headache, not elsewhere classified"),
    ("G47.00", "Insomnia, unspecified"),
    ("G89.29", "Other chronic pain"),
    
    # Eye diseases (H00-H59)
    ("H10.9", "Conjunctivitis, unspecified"),
    ("H52.13", "Myopia, bilateral"),
    ("H53.9", "Visual disturbance, unspecified"),
    
    # Ear diseases (H60-H95)
    ("H60.90", "Unspecified otitis externa, unspecified ear"),
    ("H65.90", "Unspecified nonsuppurative otitis media, unspecified ear"),
    ("H66.90", "Otitis media, unspecified, unspecified ear"),
    ("H91.90", "Unspecified hearing loss, unspecified ear"),
    
    # Circulatory system (I00-I99)
    ("I10", "Essential (primary) hypertension"),
    ("I11.0", "Hypertensive heart disease with heart failure"),
    ("I20.9", "Angina pectoris, unspecified"),
    ("I21.9", "Acute myocardial infarction, unspecified"),
    ("I25.10", "Atherosclerotic heart disease of native coronary artery without angina pectoris"),
    ("I48.91", "Unspecified atrial fibrillation"),
    ("I50.9", "Heart failure, unspecified"),
    ("I63.9", "Cerebral infarction, unspecified"),
    ("I64", "Stroke, not specified as hemorrhage or infarction"),
    ("I73.9", "Peripheral vascular disease, unspecified"),
    
    # Respiratory system (J00-J99)
    ("J00", "Acute nasopharyngitis [common cold]"),
    ("J01.90", "Acute sinusitis, unspecified"),
    ("J02.9", "Acute pharyngitis, unspecified"),
    ("J03.90", "Acute tonsillitis, unspecified"),
    ("J06.9", "Acute upper respiratory infection, unspecified"),
    ("J18.9", "Pneumonia, unspecified organism"),
    ("J20.9", "Acute bronchitis, unspecified"),
    ("J30.9", "Allergic rhinitis, unspecified"),
    ("J40", "Bronchitis, not specified as acute or chronic"),
    ("J44.0", "Chronic obstructive pulmonary disease with acute lower respiratory infection"),
    ("J44.9", "Chronic obstructive pulmonary disease, unspecified"),
    ("J45.909", "Unspecified asthma, uncomplicated"),
    
    # Digestive system (K00-K95)
    ("K21.9", "Gastro-esophageal reflux disease without esophagitis"),
    ("K25.9", "Gastric ulcer, unspecified as acute or chronic, without hemorrhage or perforation"),
    ("K29.70", "Gastritis, unspecified, without bleeding"),
    ("K30", "Functional dyspepsia"),
    ("K50.90", "Crohn's disease, unspecified, without complications"),
    ("K51.90", "Ulcerative colitis, unspecified, without complications"),
    ("K58.9", "Irritable bowel syndrome without diarrhea"),
    ("K59.00", "Constipation, unspecified"),
    ("K80.20", "Calculus of gallbladder without cholecystitis without obstruction"),
    
    # Skin diseases (L00-L99)
    ("L20.9", "Atopic dermatitis, unspecified"),
    ("L29.9", "Pruritus, unspecified"),
    ("L30.9", "Dermatitis, unspecified"),
    ("L50.9", "Urticaria, unspecified"),
    ("L70.0", "Acne vulgaris"),
    
    # Musculoskeletal system (M00-M99)
    ("M15.9", "Polyosteoarthritis, unspecified"),
    ("M17.9", "Osteoarthritis of knee, unspecified"),
    ("M19.90", "Unspecified osteoarthritis, unspecified site"),
    ("M25.50", "Pain in unspecified joint"),
    ("M54.2", "Cervicalgia"),
    ("M54.5", "Low back pain"),
    ("M79.1", "Myalgia"),
    ("M79.3", "Panniculitis, unspecified"),
    
    # Genitourinary system (N00-N99)
    ("N18.9", "Chronic kidney disease, unspecified"),
    ("N30.90", "Cystitis, unspecified without hematuria"),
    ("N39.0", "Urinary tract infection, site not specified"),
    ("N40.0", "Benign prostatic hyperplasia without lower urinary tract symptoms"),
    ("N76.0", "Acute vaginitis"),
    ("N94.6", "Dysmenorrhea, unspecified"),
    
    # Pregnancy (O00-O9A)
    ("O09.90", "Supervision of high risk pregnancy, unspecified, unspecified trimester"),
    ("O80", "Encounter for full-term uncomplicated delivery"),
    
    # Symptoms and signs (R00-R99)
    ("R05", "Cough"),
    ("R06.02", "Shortness of breath"),
    ("R07.9", "Chest pain, unspecified"),
    ("R10.9", "Unspecified abdominal pain"),
    ("R11.0", "Nausea"),
    ("R50.9", "Fever, unspecified"),
    ("R51", "Headache"),
    ("R53.83", "Other fatigue"),
]


def init_database():
    """Initialize database with tables and sample data"""
    print("Creating database tables...")
    models.Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Check if diagnosis codes already exist
        existing_codes = db.query(models.DiagnosisCode).count()
        if existing_codes > 0:
            print(f"Database already contains {existing_codes} diagnosis codes.")
        else:
            print("Populating diagnosis codes...")
            for code, description in ICD10_CODES:
                diagnosis = models.DiagnosisCode(code=code, description=description)
                db.add(diagnosis)
            db.commit()
            print(f"Added {len(ICD10_CODES)} ICD-10 diagnosis codes.")
        
        # Create default doctor account
        existing_doctor = db.query(models.Doctor).filter(
            models.Doctor.email == "doctor@clinic.com"
        ).first()
        
        if existing_doctor:
            print("Default doctor account already exists.")
        else:
            print("Creating default doctor account...")
            default_doctor = models.Doctor(
                email="doctor@clinic.com",
                full_name="Dr. John Smith",
                hashed_password=get_password_hash("password123")
            )
            db.add(default_doctor)
            db.commit()
            print("Default doctor account created:")
            print("  Email: doctor@clinic.com")
            print("  Password: password123")
        
        print("\nDatabase initialization complete!")
        
    except Exception as e:
        print(f"Error initializing database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    init_database()
