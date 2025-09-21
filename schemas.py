from pydantic import BaseModel
from typing import List, Optional

class ApplicantCreate(BaseModel):
    name: str
    age: int
    district: str
    tier_city: bool = False
    education: dict   # e.g., {"degree": "B.Tech", "year": 2024}
    skills: List[str]
    location_pref: List[str]
    past_internships: Optional[int] = 0
