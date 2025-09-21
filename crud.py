from sqlalchemy.orm import Session
from models import Applicant

def create_applicant(db: Session, applicant_data: dict):
    new_applicant = Applicant(**applicant_data)
    db.add(new_applicant)
    db.commit()
    db.refresh(new_applicant)
    return new_applicant
