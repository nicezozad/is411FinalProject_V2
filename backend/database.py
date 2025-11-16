# backend/database.py
from sqlmodel import SQLModel, create_engine

# ชี้ไปไฟล์ฐานข้อมูล
DATABASE_URL = "sqlite:///database.db"
engine = create_engine(DATABASE_URL, echo=False)

def init_db():
    from model import FarmerPersonalDB, FarmerFarmDB, FarmerDurianDB
    SQLModel.metadata.create_all(engine)
