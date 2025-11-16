// src/routes/farmer/[id]/survey/+page.server.js
// @ts-nocheck
import { error } from "@sveltejs/kit";

const API = "http://localhost:8000";

export async function load({ params, fetch }) {
  const id = params.id;

  // เช็กก่อนว่ามี farmer จริงไหม
  try {
    const res = await fetch(`${API}/farmer/${id}/personal`);
    if (!res.ok) {
      throw error(404, "ไม่พบข้อมูลเกษตรกร");
    }
  } catch (e) {
    throw error(500, "เชื่อมต่อเซิร์ฟเวอร์ไม่ได้");
  }

  return {
    farmerId: id
  };
}
