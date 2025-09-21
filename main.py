from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from db_connection import SessionLocal, Base, engine
from models import Applicant
from schemas import ApplicantCreate
import crud

Base.metadata.create_all(bind=engine)

app = FastAPI(title="PM Internship Matching Engine")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "PM Internship Scheme Matching Engine is running"}

# POST endpoint to create applicant
@app.post("/applicants/")
def add_applicant(applicant: ApplicantCreate, db: Session = Depends(get_db)):
    try:
        created_applicant = crud.create_applicant(db, applicant.dict())
        return {"id": created_applicant.id, "name": created_applicant.name}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
