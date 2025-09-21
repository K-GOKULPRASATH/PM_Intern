from sqlalchemy import Column, Integer, String, JSON, Boolean, Float, ARRAY
from db_connection import Base

class Applicant(Base):
    __tablename__ = "applicants"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    district = Column(String)
    tier_city = Column(Boolean, default=False)
    education = Column(JSON)
    skills = Column(ARRAY(String))
    location_pref = Column(ARRAY(String))
    past_internships = Column(Integer, default=0)
    eligibility_checked = Column(Boolean, default=False)

class Internship(Base):
    __tablename__ = "internships"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    company = Column(String)
    sector = Column(String)
    location = Column(String)
    skills_required = Column(ARRAY(String))
    qualification_req = Column(String)
    capacity = Column(Integer)
    quota = Column(JSON)  # e.g., {"rural":0.2, "sc":0.1}

class Match(Base):
    __tablename__ = "matches"
    id = Column(Integer, primary_key=True, index=True)
    applicant_id = Column(Integer)
    internship_id = Column(Integer)
    score = Column(Float)
    assigned = Column(Boolean, default=False)
    rationale = Column(JSON)
