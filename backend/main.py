from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from backend.ai import generate_health_prediction

from backend import crud, models, schemas
from backend.database import Base, engine
from backend.dependencies import get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Health Prediction API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "Health Prediction API is running!"}


@app.get("/patients", response_model=list[schemas.PatientResponse])
def get_patients(db: Session = Depends(get_db)):
    return crud.get_all_patients(db)


@app.post("/patients", response_model=schemas.PatientResponse)
def create_patient(
    patient: schemas.PatientCreate,
    db: Session = Depends(get_db),
):
    # Check if email already exists
    existing_patient = crud.get_patient_by_email(
        db,
        patient.email
    )

    if existing_patient:
        raise HTTPException(
            status_code=400,
            detail="A patient with this email already exists."
        )

    remarks = generate_health_prediction(
    glucose=patient.glucose,
    haemoglobin=patient.haemoglobin,
    cholesterol=patient.cholesterol,
    )

    return crud.create_patient(
        db=db,
        patient=patient,
        remarks=remarks
    )

@app.get("/patients/{patient_id}", response_model=schemas.PatientResponse)
def get_patient(
    patient_id: int,
    db: Session = Depends(get_db),
):
    patient = crud.get_patient(db, patient_id)

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found."
        )

    return patient

@app.put("/patients/{patient_id}", response_model=schemas.PatientResponse)
def update_patient(
    patient_id: int,
    patient_update: schemas.PatientUpdate,
    db: Session = Depends(get_db),
):
    db_patient = crud.get_patient(db, patient_id)

    if not db_patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found."
        )

    # Check if email is being changed to one that already exists
    if (
        patient_update.email is not None
        and patient_update.email != db_patient.email
    ):
        existing_patient = crud.get_patient_by_email(
            db,
            patient_update.email
        )

        if existing_patient:
            raise HTTPException(
                status_code=400,
                detail="A patient with this email already exists."
            )

    # Use updated values if provided, otherwise keep existing values
    glucose = (
        patient_update.glucose
        if patient_update.glucose is not None
        else db_patient.glucose
    )

    haemoglobin = (
        patient_update.haemoglobin
        if patient_update.haemoglobin is not None
        else db_patient.haemoglobin
    )

    cholesterol = (
        patient_update.cholesterol
        if patient_update.cholesterol is not None
        else db_patient.cholesterol
    )

    remarks = generate_health_prediction(
        glucose=glucose,
        haemoglobin=haemoglobin,
        cholesterol=cholesterol
    )

    return crud.update_patient(
        db=db,
        db_patient=db_patient,
        patient_update=patient_update,
        remarks=remarks
    )

@app.delete("/patients/{patient_id}")
def delete_patient(
    patient_id: int,
    db: Session = Depends(get_db),
):
    db_patient = crud.get_patient(db, patient_id)

    if not db_patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found."
        )

    crud.delete_patient(db, db_patient)

    return {
        "message": "Patient deleted successfully."
    }
