// src/lib/server/database.js
// API Layer กลางของโปรเจกต์ (เชื่อม FastAPI)

import { error } from "@sveltejs/kit";

const API = "http://localhost:8000";

/* --------------------------------------------
   ฟังก์ชันยิง API กลาง (ใช้ทุกที่)
-------------------------------------------- */
// @ts-ignore
async function api(path, method = "GET", body = null) {
  const options = { method, headers: {} };

  // JSON (register/personal/farm/durian/generic survey)
  // @ts-ignore
  if (body && !(body instanceof FormData)) {
    // @ts-ignore
    options.headers["Content-Type"] = "application/json";
    // @ts-ignore
    options.body = JSON.stringify(body);
  }

  // FormData (water/soil)
  // @ts-ignore
  if (body instanceof FormData) {
    // @ts-ignore
    options.body = body; // ไม่ต้องตั้ง header
  }

  const res = await fetch(`${API}${path}`, options);

  if (!res.ok) {
    const msg = await res.text();
    throw error(res.status, msg || "Server Error");
  }

  return await res.json();
}

/* --------------------------------------------
   Validation กลาง
-------------------------------------------- */
// @ts-ignore
export function validatePersonal(d) {
  if (!d.firstname?.trim()) throw error(400, "กรุณากรอกชื่อ");
  if (!d.lastname?.trim()) throw error(400, "กรุณากรอกนามสกุล");

  if (!d.email?.includes("@"))
    throw error(400, "อีเมลไม่ถูกต้อง");

  if (!d.phone_number || d.phone_number.length !== 10)
    throw error(400, "เบอร์โทรศัพท์ต้องมี 10 หลัก");
}

// @ts-ignore
export function validateRegister(d) {
  if (!d.user_type?.trim()) throw error(400, "กรุณาเลือกประเภทผู้ใช้");
  if (!d.prefix?.trim()) throw error(400, "กรุณาเลือกคำนำหน้า");

  if (!d.id_number || d.id_number.length !== 13)
    throw error(400, "เลขบัตรประชาชนต้องมี 13 หลัก");

  if (!d.address?.trim()) throw error(400, "กรุณากรอกที่อยู่");
  if (!d.birthday) throw error(400, "กรุณาเลือกวันเกิด");

  validatePersonal(d);

  if (!d.durian_type) throw error(400, "กรุณาเลือกพันธุ์ทุเรียน");
  if (d.durian_type === "อื่นๆ" && !d.durian_other.trim())
    throw error(400, "กรุณาระบุพันธุ์ทุเรียนอื่นๆ");
}

/* --------------------------------------------
   REGISTER
-------------------------------------------- */
// @ts-ignore
export async function registerFarmer(payload) {
  validateRegister(payload);

  // birthday ว่าง = null
  if (payload.birthday === "") payload.birthday = null;

  return await api("/register", "POST", payload);
}

/* --------------------------------------------
   PERSONAL
-------------------------------------------- */
// @ts-ignore
export async function getPersonal(fid) {
  try {
    return await api(`/farmer/${fid}/personal`);
  } catch (err) {
    // @ts-ignore
    if (err.status === 404) {
      return {
        user_type: "",
        prefix: "",
        firstname: "",
        lastname: "",
        id_number: "",
        phone_number: "",
        email: "",
        idcard_file: "",
        birthday: "",
        address: ""
      };
    }
    throw err;
  }
}

// @ts-ignore
export async function savePersonal(fid, data) {
  validatePersonal(data);

  if (data.birthday === "") data.birthday = null;

  return await api(`/farmer/${fid}/personal`, "PUT", data);
}

// DURIAN PROFILE (ของแต่ละเกษตรกร)

// @ts-ignore
export async function getDurian(fid) {
  const res = await fetch(`http://localhost:8000/farmer/${fid}/durian`);
  if (!res.ok) return {};
  return await res.json();
}

// @ts-ignore
export async function saveDurian(fid, data) {
  const res = await fetch(`http://localhost:8000/farmer/${fid}/durian`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });

  if (!res.ok) throw new Error(await res.text());
  return await res.json();
}