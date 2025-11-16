// @ts-nocheck

import { fail, redirect } from '@sveltejs/kit';
import { getPersonal, savePersonal } from '$lib/server/database.js';

// โหลดข้อมูลส่วนตัวของเกษตรกร
export async function load({ params }) {
  const fid = params.id;

  try {
    const personal = await getPersonal(fid);
    return { personal };
  } catch (err) {
    return { personal: null, error: err.message };
  }
}

export const actions = {
  submit: async ({ params, request }) => {
    const fid = params.id;
    const formData = Object.fromEntries(await request.formData());

    try {
      await savePersonal(fid, formData);
    } catch (err) {
      return fail(err.status || 500, {
        error: err.message || "บันทึกข้อมูลล้มเหลว"
      });
    }

    throw redirect(303, `/farmer/${fid}/profile?saved=1`);
  }
};
