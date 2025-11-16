// src/routes/farmer/[id]/profile/durian/+page.server.js
// @ts-nocheck
import { fail, redirect } from "@sveltejs/kit";

const API = "http://localhost:8000";

function toInt(v) {
  if (v === null || v === undefined) return null;
  const t = String(v).trim();
  return t === "" ? null : Number(t);
}

export async function load({ params, fetch }) {
  const id = params.id;

  try {
    const res = await fetch(`${API}/farmer/${id}/durian`);
    if (!res.ok) return { farmerId: id, durian: null };

    return { farmerId: id, durian: await res.json() };
  } catch {
    return { farmerId: id, durian: null };
  }
}

export const actions = {
  submit: async ({ params, request }) => {
    const id = params.id;
    const form = await request.formData();

    const payload = {
      durian_type: form.get("durian_type"),
      durian_other: form.get("durian_other") || null,
      durian_age: toInt(form.get("durian_age")),
      tree_count: toInt(form.get("tree_count")),
      flowering_startdate: form.get("flowering_startdate") || null,
      harvest_month: form.get("harvest_month") || null,
      weight_expected: toInt(form.get("weight_expected"))
    };

    console.log("=== DURIAN SUBMIT PAYLOAD ===", payload);

    try {
      const res = await fetch(`${API}/farmer/${id}/durian`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });

      if (!res.ok) {
        return fail(res.status, { error: await res.text() });
      }

      throw redirect(303, `../profile?updated=durian`);

    } catch (err) {
      console.log("ACTION ERROR:", err);

      // ✔ redirect ต้องปล่อยให้ทำงานต่อ
      if (err && err.status >= 300 && err.status < 400) {
        throw err;
      }

      return fail(500, { error: "เชื่อมต่อเซิร์ฟเวอร์ไม่ได้" });
    }
  }
};
