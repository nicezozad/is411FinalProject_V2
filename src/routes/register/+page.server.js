// @ts-nocheck
import { fail, redirect } from "@sveltejs/kit";

const API = "http://localhost:8000";

export const actions = {
  register: async ({ request }) => {

    // ------------ TRY ONLY FOR FETCH ------------
    let data;
    try {
      const form = await request.formData();

      const payload = {
        user_type: form.get("user_type"),
        prefix: form.get("prefix"),
        firstname: form.get("firstname"),
        lastname: form.get("lastname"),
        id_number: form.get("id_number"),
        phone_number: form.get("phone_number"),
        email: form.get("email"),
        idcard_file: form.get("idcard_file"),
        birthday: form.get("birthday") || null,
        address: form.get("address") || "",
        durian_type: form.get("durian_type"),
        durian_other: form.get("durian_other") || ""
      };

      const res = await fetch(`${API}/register`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });

      if (!res.ok) {
        return fail(res.status, { error: await res.text() });
      }

      data = await res.json();
    }

    catch (err) {
      return fail(500, { error: "เชื่อมต่อเซิร์ฟเวอร์ไม่ได้" });
    }

    // ------------ redirect อยู่นอก try ------------
    return redirect(303, `/farmer/${data.farmer_id}/survey?saved=register`);
  }
};
