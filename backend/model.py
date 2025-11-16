# backend/model.py
from datetime import date, datetime
from typing import Optional, Dict, Any
from sqlalchemy import JSON
from pydantic import BaseModel, EmailStr
from sqlmodel import Field, SQLModel


# ----------------------------------------------------
# SQLModel (เก็บใน DB)
# ----------------------------------------------------
class FarmerPersonalDB(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    farmer_id: str = Field(index=True, unique=True)

    user_type: str
    prefix: str
    firstname: str
    lastname: str
    id_number: str
    phone_number: str
    email: str

    idcard_file: Optional[str] = ""
    birthday: Optional[date] = None
    address: Optional[str] = ""


class FarmerFarmDB(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    farmer_id: str = Field(index=True, unique=True)
    location: str = ""


class FarmerDurianDB(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    farmer_id: str = Field(index=True, unique=True)

    durian_type: str
    durian_other: Optional[str] = None
    durian_age: Optional[int] = None
    tree_count: Optional[int] = None
    flowering_startdate: Optional[date] = None
    harvest_month: Optional[str] = None
    weight_expected: Optional[int] = None

# ----------------------------------------------------
# API Schema (Frontend <-> Backend)
# ----------------------------------------------------
class FarmerPersonalCreate(BaseModel):
    user_type: str
    prefix: str
    firstname: str
    lastname: str
    id_number: str
    phone_number: str
    email: EmailStr

    idcard_file: Optional[str] = ""
    birthday: Optional[date] = None
    address: Optional[str] = ""


class FarmerPersonalOut(FarmerPersonalCreate):
    id: int
    farmer_id: str


class FarmerFarmCreate(BaseModel):
    location: str


class FarmerFarmOut(FarmerFarmCreate):
    id: int
    farmer_id: str


class FarmerDurianCreateFull(BaseModel):
    durian_type: str
    durian_other: Optional[str] = None
    durian_age: Optional[int] = None
    tree_count: Optional[int] = None
    flowering_startdate: Optional[date] = None
    harvest_month: Optional[str] = None
    weight_expected: Optional[int] = None



class FarmerDurianOut(FarmerDurianCreateFull):
    id: int
    farmer_id: str


class FacilitiesRecord(BaseModel):
    q1: str
    q2: str
    q3: str
    q4: str
    q5: str
    q6: str
    q7: str
    q8: str


class SurveyRecord(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    farmer_id: str = Field(index=True)
    category: str = Field(index=True)
    answers: dict = Field(sa_type=JSON)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class SurveySubmit(BaseModel):
    answers: Dict[str, Any]


# ---------------- WATER SURVEY ----------------
class WaterSurveyDB(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    farmer_id: str = Field(index=True)

    q1: str
    q1_other: Optional[str] = ""
    q2: str
    q3_file: Optional[str] = ""
    q4: str


class WaterSurveyCreate(BaseModel):
    q1: str
    q1_other: Optional[str] = ""
    q2: str
    q3_file: Optional[str] = ""
    q4: str


class WaterSurveyOut(WaterSurveyCreate):
    id: int
    farmer_id: str


# ---------------- SOIL SURVEY ----------------
class SoilSurveyDB(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    farmer_id: str = Field(index=True)

    q1: str
    q2: str
    q3: str
    q4: str
    q5: str
    q6_file: Optional[str] = ""


class SoilSurveyCreate(BaseModel):
    q1: str
    q2: str
    q3: str
    q4: str
    q5: str
    q6_file: Optional[str] = ""


class SoilSurveyOut(SoilSurveyCreate):
    id: int
    farmer_id: str


# ---------------- REGISTER BODY ----------------
class RegisterBody(BaseModel):
    user_type: str
    prefix: str
    firstname: str
    lastname: str
    id_number: str
    phone_number: str
    email: EmailStr
    idcard_file: str | None = ""
    birthday: date | None = None
    address: str | None = ""

    durian_type: str
    durian_other: str | None = ""
