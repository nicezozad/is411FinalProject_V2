// src/routes/farmer/[id]/profile/+page.server.js
// @ts-nocheck

export async function load({ params, fetch, url }) {
  const id = params.id;
  const base = `http://127.0.0.1:8000/farmer/${id}`;

  // อ่าน saved=1 เพื่อขึ้นข้อความ "บันทึกสำเร็จ"
  const saved = url.searchParams.get("saved") === "1";

  async function get(path) {
    try {
      const res = await fetch(`${base}/${path}`);
      if (!res.ok) return null;
      return await res.json();
    } catch (err) {
      console.log("Load error:", err);
      return null;
    }
  }

  return {
    farmerId: id,
    saved,                        // <── ส่งค่าเข้าไปที่หน้า Svelte
    personal: await get("personal"),
    durian: await get("durian"),
    farm: await get("farm"),
    titledeed: await get("titledeed")
  };
}
