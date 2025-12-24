from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Dict, List, Optional
import re


class TechnicalScreening(BaseModel):
    tech_stack: List[str] = Field(..., description="Technologies declared by the candidate")

    technical_questions: Optional[Dict[str, List[str]]] = Field(default=None, description="Technical questions generated per technology")

    technical_answers: Optional[Dict[str, List[str]]] = Field(default=None, description="Candidate answers grouped by technology")


class CandidateProfile(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100, description="Full name of the candidate", examples=["Geeta Pandey"])

    email: EmailStr = Field(..., description="Valid email address of the candidate")

    phone: str = Field(..., description="10-digit phone number", examples=["9876543210"])

    years_of_experience: int = Field(..., ge=0, le=50, description="Total years of professional experience")

    location: str = Field(..., min_length=2, max_length=100, description="Current city or location")

    certifications: Optional[List[str]] = Field(default=None, description="Relevant certifications if provided")

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str) -> str:
        if not re.fullmatch(r"\d{10}", value):
            raise ValueError("Phone number must be exactly 10 digits")
        return value





