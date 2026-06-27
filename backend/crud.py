from sqlalchemy.orm import Session

from backend import models, schemas


def create_patient(db: Session, patient: schemas.PatientCreate, remarks: str):
    db_patient = models.Patient(
        full_name=patient.full_name,
        date_of_birth=patient.date_of_birth,
        email=patient.email,
        glucose=patient.glucose,
        haemoglobin=patient.haemoglobin,
        cholesterol=patient.cholesterol,
        remarks=remarks,
    )

    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)

    return db_patient


def get_all_patients(db: Session):
    return db.query(models.Patient).all()


def get_patient(db: Session, patient_id: int):
    return (
        db.query(models.Patient)
        .filter(models.Patient.id == patient_id)
        .first()
    )


def update_patient(
    db: Session,
    db_patient,
    patient_update,
    remarks: str
):
    update_data = patient_update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_patient, key, value)

    db_patient.remarks = remarks

    db.commit()
    db.refresh(db_patient)

    return db_patient



def delete_patient(db: Session, db_patient):
    db.delete(db_patient)
    db.commit()

def get_patient_by_email(db: Session, email: str):
    return (
        db.query(models.Patient)
        .filter(models.Patient.email == email)
        .first()
    )