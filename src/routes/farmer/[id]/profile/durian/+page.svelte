<script>
// @ts-nocheck
export let data;
export let form;

let durian = data.durian || {};

// ค่าฟอร์ม
let durian_type = form?.durian_type ?? durian.durian_type ?? "";
let durian_other = form?.durian_other ?? durian.durian_other ?? "";

let durian_age = form?.durian_age ?? durian.durian_age ?? "";
let tree_count = form?.tree_count ?? durian.tree_count ?? "";
let flowering_startdate = form?.flowering_startdate ?? durian.flowering_startdate ?? "";
let harvest_month = form?.harvest_month ?? durian.harvest_month ?? "";
let weight_expected = form?.weight_expected ?? durian.weight_expected ?? "";

let serverError = form?.error || "";

// popup แจ้งเตือน
let popupMessage = "";
let showPopup = false;

if (typeof window !== "undefined") {
  const p = new URLSearchParams(window.location.search);

  if (p.get("saved") === "durian") {
    popupMessage = "บันทึกข้อมูลสำเร็จ";
    showPopup = true;
  }

  if (showPopup) {
    history.replaceState(null, "", window.location.pathname);
    setTimeout(() => (showPopup = false), 2500);
  }
}
</script>

<h1>ข้อมูลทุเรียน</h1>

{#if serverError}
  <p style="color:#b91c1c">{serverError}</p>
{/if}

<form method="POST" action="?/submit">

  <div class="card">
    <label>พันธุ์ทุเรียน</label>
    <select name="durian_type" bind:value={durian_type} required>
      <option value="">-- เลือกพันธุ์ --</option>
      <option value="หมอนทอง">หมอนทอง</option>
      <option value="ชะนี">ชะนี</option>
      <option value="ก้านยาว">ก้านยาว</option>
      <option value="พวงมณี">พวงมณี</option>
      <option value="อื่นๆ">อื่นๆ</option>
    </select>
  </div>

  {#if durian_type === "อื่นๆ"}
    <div class="card">
      <label>ระบุพันธุ์อื่นๆ</label>
      <input type="text" name="durian_other" bind:value={durian_other} required>
    </div>
  {/if}

  <div class="card">
    <label>อายุทุเรียน (ปี)</label>
    <input type="number" name="durian_age" min="0" bind:value={durian_age}>
  </div>

  <div class="card">
    <label>จำนวนต้น</label>
    <input type="number" name="tree_count" min="0" bind:value={tree_count}>
  </div>

  <div class="card">
    <label>วันที่เริ่มออกดอก</label>
    <input type="date" name="flowering_startdate" bind:value={flowering_startdate}>
  </div>

  <div class="card">
    <label>คาดว่าจะเก็บเกี่ยวเดือน</label>
    <input type="text" name="harvest_month" bind:value={harvest_month}>
  </div>

  <div class="card">
    <label>ผลผลิตที่คาดว่าจะได้รับ (กก.)</label>
    <input type="number" min="0" name="weight_expected" bind:value={weight_expected}>
  </div>

  <button class="submit">บันทึกข้อมูล</button>
</form>

{#if showPopup}
  <div class="popup">{popupMessage}</div>
{/if}

<style>
.card {
  background: white;
  padding: 14px;
  border: 1px solid #ddd;
  border-radius: 8px;
  margin-bottom: 12px;
}

.submit {
  background: #16a34a;
  color: white;
  padding: 10px 18px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: bold;
}

.popup {
  position: fixed;
  bottom: 20px;
  right: 20px;
  background: #16a34a;
  color: white;
  padding: 14px 22px;
  border-radius: 10px;
  font-weight: bold;
  box-shadow: 0 4px 12px rgba(0,0,0,0.2);
}
</style>
