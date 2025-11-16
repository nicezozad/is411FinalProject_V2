// src/routes/farmer/[id]/survey/water/+page.server.js
// @ts-nocheck
import { fail, redirect } from "@sveltejs/kit";

const API = "http://localhost:8000";

export async function load({ params, fetch }) {
  const id = params.id;

  try {
    const res = await fetch(`${API}/farmer/${id}/survey/water`);
    if (!res.ok) {
      return { farmerId: id, water: null };
    }
    return { farmerId: id, water: await res.json() };

  } catch (e) {
    console.log("LOAD ERROR:", e);
    return { farmerId: id, water: null };
  }
}

export const actions = {

  submit: async ({ params, request }) => {
    const id = params.id;
    const form = await request.formData(); // fd จาก frontend

    try {
      const res = await fetch(`${API}/farmer/${id}/survey/water`, {
        method: "POST",
        body: form    // <<< ส่งไฟล์ตรง ๆ
      });

      if (!res.ok) {
        const msg = await res.text();
        return fail(res.status, { error: msg });
      }

      throw redirect(303, `./?saved=1`);

    } catch (e) {
      console.log("ACTION SUBMIT ERROR:", e);
      return fail(500, { error: "เซิร์ฟเวอร์ผิดพลาด" });
    }
  },

  reset: async ({ params }) => {
    const id = params.id;
    try {
      const res = await fetch(`${API}/farmer/${id}/survey/water`, {
        method: "DELETE"
      });

      if (!res.ok) {
        const msg = await res.text();
        return fail(res.status, { error: msg });
      }

      throw redirect(303, `./?reset=1`);

    } catch (e) {
      console.log("RESET ERROR:", e);
      return fail(500, { error: "เซิร์ฟเวอร์ผิดพลาด" });
    }
  }
};
