from pathlib import Path
from fastapi import FastAPI, HTTPException, UploadFile, File, Form, Request
import time
from sqlmodel import Session, select, delete
from fastapi.middleware.cors import CORSMiddleware
from database import engine, init_db
from typing import Optional
from model import (
    FarmerDurianCreateFull,
    FarmerPersonalDB,
    FarmerPersonalCreate,
    FarmerPersonalOut,
    FarmerFarmDB,
    FarmerFarmCreate,
    FarmerFarmOut,
    FarmerDurianDB,
    FarmerDurianOut,
    RegisterBody,
    SurveyRecord,
    SurveySubmit,

    # water
    WaterSurveyDB,
    WaterSurveyOut,
    SoilSurveyDB,
    SoilSurveyCreate,
    SoilSurveyOut,
)

from pydantic import BaseModel, EmailStr
from datetime import date, datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],           
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_ROOT = Path(__file__).parent / "uploads"
WATER_UPLOAD_DIR = UPLOAD_ROOT / "water"

# --------------------------------------------------------
# Helper: generate farmer ID เช่น F001, F002
# --------------------------------------------------------
def generate_farmer_id(session: Session) -> str:
    rows = session.exec(select(FarmerPersonalDB)).all()
    if not rows:
        return "F001"

    nums = []
    for r in rows:
        try:
            nums.append(int(r.farmer_id.replace("F", "")))
        except:
            continue

    if not nums:
        return "F001"

    new_num = max(nums) + 1
    return f"F{new_num:03d}"


# --------------------------------------------------------
# REGISTER API
# --------------------------------------------------------
@app.post("/register")
def register_farmer(body: RegisterBody):
    try:
        # validate (ป้องกัน None)
        if not body.durian_type or body.durian_type.strip() == "":
            raise HTTPException(400, "durian_type is required")

        with Session(engine) as session:

            # สร้าง farmer_id ใหม่
            farmer_id = generate_farmer_id(session)

            # 1) INSERT personal
            personal = FarmerPersonalDB(
                farmer_id=farmer_id,
                user_type=body.user_type,
                prefix=body.prefix,
                firstname=body.firstname,
                lastname=body.lastname,
                id_number=body.id_number,
                phone_number=body.phone_number,
                email=body.email,
                idcard_file=body.idcard_file or "",
                birthday=body.birthday,
                address=body.address or ""
            )
            session.add(personal)

            # 2) INSERT durian (cast string ป้องกัน None)
            durian = FarmerDurianDB(
                farmer_id=farmer_id,
                durian_type=str(body.durian_type),
                durian_other=str(body.durian_other or "")
            )
            session.add(durian)

            # commit พร้อมกัน
            session.commit()

            return {
                "farmer_id": farmer_id,
                "message": "register success"
            }

    except Exception as e:
        print("REGISTER ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))



# --------------------------------------------------------
# PERSONAL
# --------------------------------------------------------
@app.get("/farmer/{fid}/personal", response_model=FarmerPersonalOut)
def read_personal(fid: str):
    with Session(engine) as session:
        row = session.exec(
            select(FarmerPersonalDB).where(FarmerPersonalDB.farmer_id == fid)
        ).first()

        if not row:
            raise HTTPException(404, "Personal profile not found")

        return row


@app.put("/farmer/{fid}/personal", response_model=FarmerPersonalOut)
def upsert_personal(fid: str, body: FarmerPersonalCreate):
    with Session(engine) as session:
        row = session.exec(
            select(FarmerPersonalDB).where(FarmerPersonalDB.farmer_id == fid)
        ).first()

        if row is None:
            row = FarmerPersonalDB(farmer_id=fid, **body.model_dump())
            session.add(row)
        else:
            for k, v in body.model_dump().items():
                setattr(row, k, v)

        session.commit()
        session.refresh(row)
        return row


# --------------------------------------------------------
# FARM
# --------------------------------------------------------
@app.get("/farmer/{fid}/farm", response_model=FarmerFarmOut)
def get_farm(fid: str):
    with Session(engine) as session:
        row = session.exec(
            select(FarmerFarmDB).where(FarmerFarmDB.farmer_id == fid)
        ).first()

        if not row:
            raise HTTPException(404, "Farm profile not found")

        return row


@app.put("/farmer/{fid}/farm", response_model=FarmerFarmOut)
def upsert_farm(fid: str, body: FarmerFarmCreate):
    with Session(engine) as session:
        row = session.exec(
            select(FarmerFarmDB).where(FarmerFarmDB.farmer_id == fid)
        ).first()

        if row is None:
            row = FarmerFarmDB(farmer_id=fid, **body.model_dump())
            session.add(row)
        else:
            row.location = body.location

        session.commit()
        session.refresh(row)
        return row


# --------------------------------------------------------
# DURIAN
# --------------------------------------------------------
@app.get("/farmer/{fid}/durian", response_model=FarmerDurianOut)
def get_durian(fid: str):
    with Session(engine) as session:
        row = session.exec(
            select(FarmerDurianDB).where(FarmerDurianDB.farmer_id == fid)
        ).first()

        if not row:
            raise HTTPException(404, "Durian profile not found")

        return row


@app.put("/farmer/{fid}/durian", response_model=FarmerDurianOut)
def upsert_durian(fid: str, body: FarmerDurianCreateFull):
    with Session(engine) as session:
        row = session.exec(
            select(FarmerDurianDB).where(FarmerDurianDB.farmer_id == fid)
        ).first()

        if row is None:
            row = FarmerDurianDB(
                farmer_id=fid,
                **body.model_dump()
            )
            session.add(row)
        else:
            row.durian_type = body.durian_type
            row.durian_other = body.durian_other
            row.durian_age = body.durian_age
            row.tree_count = body.tree_count
            row.flowering_startdate = body.flowering_startdate
            row.harvest_month = body.harvest_month
            row.weight_expected = body.weight_expected

        session.commit()
        session.refresh(row)
        return row



# ========================================================
#                 !!! WATER SURVEY 
# ========================================================
@app.get("/farmer/{fid}/survey/water", response_model=WaterSurveyOut | None)
def get_water_survey(fid: str):
    with Session(engine) as session:
        row = session.exec(
            select(WaterSurveyDB).where(WaterSurveyDB.farmer_id == fid)
        ).first()
        return row


@app.post("/farmer/{fid}/survey/water")
async def save_water_survey(
    fid: str,
    q1: str = Form(...),
    q1Other: str | None = Form(None),
    q2: str = Form(...),
    q4: str = Form(...),
    q3: UploadFile | None = File(None)
):

    print("=== DEBUG WATER SURVEY ===")
    print("FID =", fid)
    print("q1 =", q1)
    print("q1Other =", q1Other)
    print("q2 =", q2)
    print("q4 =", q4)
    print("q3 =", q3.filename if q3 else None)

    with Session(engine) as session:
        # ลบของเดิมก่อน
        session.exec(
            delete(WaterSurveyDB).where(WaterSurveyDB.farmer_id == fid)
        )

        # จัดการ q3 (ไฟล์)
        filename = None
        if q3:
            ext = q3.filename.split(".")[-1]
            filename = f"{fid}_{int(time.time())}.{ext}"
            path = WATER_UPLOAD_DIR / filename
            path.write_bytes(await q3.read())

        # สร้าง record ใหม่
        new_row = WaterSurveyDB(
            farmer_id=fid,
            q1=q1,
            q1_other=q1Other if q1 == "อื่นๆ" else "",
            q2=q2,
            q3_file=filename,
            q4=q4,
        )

        print("=== TRY INSERT ===")
        print(new_row)

        session.add(new_row)
        session.commit()
        session.refresh(new_row)

        print("=== INSERTED ===")
        print(new_row)

        return {"status": "ok"}



@app.delete("/farmer/{fid}/survey/water")
def reset_water_survey(fid: str):
    with Session(engine) as session:
        row = session.exec(
            select(WaterSurveyDB).where(WaterSurveyDB.farmer_id == fid)
        ).first()

        if row:
            if row.q3_file:
                file_path = WATER_UPLOAD_DIR / row.q3_file
                if file_path.exists():
                    file_path.unlink()

            session.delete(row)
            session.commit()

        return {"message": "deleted"}

# ========================================================
#                 SOIL SURVEY
# ========================================================

SOIL_UPLOAD_DIR = UPLOAD_ROOT / "soil"

@app.on_event("startup")
def on_startup():
    init_db()
    UPLOAD_ROOT.mkdir(exist_ok=True)
    WATER_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    SOIL_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@app.get("/farmer/{fid}/survey/soil", response_model=SoilSurveyOut | None)
def get_soil_survey(fid: str):
    with Session(engine) as session:
        row = session.exec(
            select(SoilSurveyDB).where(SoilSurveyDB.farmer_id == fid)
        ).first()
        return row


@app.post("/farmer/{fid}/survey/soil", response_model=SoilSurveyOut)
async def save_soil_survey(
    fid: str,
    q1: str = Form(...),
    q2: str = Form(...),
    q3: str = Form(...),
    q4: str = Form(...),
    q5: str = Form(...),
    q6: UploadFile | None = File(None)
):
    print("=== DEBUG SOIL ===")
    print("FID =", fid)
    print("q1 =", q1)
    print("q2 =", q2)
    print("q3 =", q3)
    print("q4 =", q4)
    print("q5 =", q5)
    print("q6 =", q6.filename if q6 else None)

    with Session(engine) as session:
        # ลบข้อมูลเก่าก่อน (วิธีที่ถูกต้อง)
        session.exec(
            delete(SoilSurveyDB).where(SoilSurveyDB.farmer_id == fid)
        )

        # จัดการไฟล์ q6
        filename = None
        if q6:
            ext = q6.filename.split(".")[-1]
            filename = f"{fid}_{int(time.time())}.{ext}"
            dest = SOIL_UPLOAD_DIR / filename
            dest.write_bytes(await q6.read())

        # สร้าง record ใหม่
        new_row = SoilSurveyDB(
            farmer_id=fid,
            q1=q1,
            q2=q2,
            q3=q3,
            q4=q4,
            q5=q5,
            q6_file=filename
        )

        print("=== TRY INSERT SOIL ===")
        print(new_row)

        session.add(new_row)
        session.commit()
        session.refresh(new_row)

        print("=== INSERTED SOIL ===")
        print(new_row)

        return new_row




@app.delete("/farmer/{fid}/survey/soil")
def reset_soil_survey(fid: str):
    with Session(engine) as session:
        row = session.exec(
            select(SoilSurveyDB).where(SoilSurveyDB.farmer_id == fid)
        ).first()

        if row:
            if row.q6_file:
                f = SOIL_UPLOAD_DIR / row.q6_file
                if f.exists():
                    f.unlink()

            session.delete(row)
            session.commit()

        return {"message": "deleted"}


# ========================================================
#                 GENERIC SURVEY (OTHER CATEGORY)
# ========================================================
@app.get("/farmer/{fid}/survey/{category}")
def read_survey(fid: str, category: str):
    with Session(engine) as session:
        row = session.exec(
            select(SurveyRecord)
            .where(SurveyRecord.farmer_id == fid)
            .where(SurveyRecord.category == category)
        ).first()

        if not row:
            return {"answers": {}, "updated_at": None}

        return row


@app.put("/farmer/{fid}/survey/{category}")
def save_survey(fid: str, category: str, body: SurveySubmit):
    with Session(engine) as session:
        row = session.exec(
            select(SurveyRecord)
            .where(SurveyRecord.farmer_id == fid)
            .where(SurveyRecord.category == category)
        ).first()

        if not row:
            row = SurveyRecord(
                farmer_id=fid,
                category=category,
                answers=body.answers
            )
            session.add(row)
        else:
            row.answers = body.answers
            row.updated_at = datetime.utcnow()

        session.commit()
        session.refresh(row)
        return row


# --------------------------------------------------------
# /farmers LIST
# --------------------------------------------------------
@app.get("/farmers")
def list_farmers():
    with Session(engine) as session:
        rows = session.exec(select(FarmerPersonalDB)).all()

        return [
            {
                "id": r.farmer_id,
                "name": f"{r.prefix}{r.firstname} {r.lastname}",
                "province": r.address or ""
            }
            for r in rows
        ]
