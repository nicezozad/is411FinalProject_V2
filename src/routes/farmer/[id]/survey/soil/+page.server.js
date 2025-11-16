// src/routes/farmer/[id]/survey/soil/+page.server.js
// @ts-nocheck
import { fail, redirect } from "@sveltejs/kit";

const API = "http://localhost:8000";

export async function load({ params, fetch }) {
  const id = params.id;

  try {
    const res = await fetch(`${API}/farmer/${id}/survey/soil`);
    if (!res.ok) return { farmerId: id, soil: null };

    return {
      farmerId: id,
      soil: await res.json()
    };
  } catch {
    return { farmerId: id, soil: null };
  }
}

export const actions = {
  submit: async ({ params, request }) => {
    const id = params.id;

    const form = await request.formData();

    try {
      const res = await fetch(`${API}/farmer/${id}/survey/soil`, {
        method: "POST",
        body: form          // สำคัญ ห้ามใส่ headers เพราะเป็น form-data
      });

      if (!res.ok) {
        return fail(res.status, { error: await res.text() });
      }

      // Redirect ไป index ของ survey
      throw redirect(303, `/farmer/${id}/survey?updated=soil`);

    } catch (err) {
      return fail(500, { error: "เชื่อมต่อเซิร์ฟเวอร์ไม่ได้" });
    }
  },

  reset: async ({ params }) => {
    const id = params.id;

    try {
      const res = await fetch(`${API}/farmer/${id}/survey/soil`, {
        method: "DELETE"
      });

      if (!res.ok) {
        return fail(res.status, { error: await res.text() });
      }

      throw redirect(303, `/farmer/${id}/survey?reset=soil`);

    } catch {
      return fail(500, { error: "เชื่อมต่อเซิร์ฟเวอร์ไม่ได้" });
    }
  }
};
