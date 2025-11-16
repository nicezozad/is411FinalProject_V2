<script>
// @ts-nocheck
export let data;
export let form;

// ข้อมูลเก่า (ถ้ามี)
const water = data.water || {};

// state ฟอร์ม
let q1 = form?.q1 ?? water.q1 ?? "";
let q1Other = form?.q1Other ?? water.q1_other ?? "";
let q2 = form?.q2 ?? water.q2 ?? "";
let q4 = form?.q4 ?? water.q4 ?? "";

// ไฟล์
let q3File = null;
let q3FileName = water.q3_file || "";
let q3Preview = "";

// popup
let popupMessage = "";
let showPopup = false;

// error จาก backend
let serverError = form?.error || "";

// modal
let showConfirmModal = false;
let submittedData = null;

// อ่าน query param (saved/reset)
if (typeof window !== "undefined") {
  const p = new URLSearchParams(window.location.search);

  if (p.get("saved") === "1") {
    popupMessage = "บันทึกข้อมูลสำเร็จ";
    showPopup = true;
  }

  if (p.get("reset") === "1") {
    popupMessage = "รีเซ็ตคำตอบสำเร็จ";
    showPopup = true;
  }

  if (showPopup) {
    history.replaceState(null, "", window.location.pathname);
    setTimeout(() => (showPopup = false), 2500);
  }
}

function handleFileChange(e) {
  const file = e.target.files?.[0];
  if (!file) return;

  q3File = file;
  q3FileName = file.name;
  q3Preview = URL.createObjectURL(file);
}

// submit → เปิด modal
function handleSubmit(e) {
  e.preventDefault();

  submittedData = {
    q1: q1 === "อื่นๆ" ? `${q1} (${q1Other})` : q1,
    q2,
    q3: q3FileName,
    q4
  };

  showConfirmModal = true;
}

// submit จริง
async function confirmSubmit() {
  showConfirmModal = false;

  const fd = new FormData();
  fd.append("q1", q1);
  fd.append("q2", q2);
  fd.append("q4", q4);

  if (q1 === "อื่นๆ") fd.append("q1Other", q1Other);

  if (q3File) {
    fd.append("q3", q3File);
  }

  const res = await fetch("?/submit", { method: "POST", body: fd });

  if (res.ok) {
    window.location.href = "./?saved=1";
  } else {
    serverError = "เซิร์ฟเวอร์ผิดพลาด";
  }
}

function closeModal() {
  showConfirmModal = false;
}
</script>



<h1>💧 แบบประเมินการจัดการน้ำ</h1>

{#if serverError}
  <p style="color:#dc2626">{serverError}</p>
{/if}

<form on:submit={handleSubmit} enctype="multipart/form-data">

  <div class="card">
    <p>1. แหล่งน้ำที่ใช้ในการปลูกมาจากไหน?</p>
    <select bind:value={q1} required>
      <option value="">-- เลือก --</option>
      <option value="น้ำบาดาล">น้ำบาดาล</option>
      <option value="คลองสาธารณะ">คลองสาธารณะ</option>
      <option value="น้ำฝน">น้ำฝน</option>
      <option value="น้ำประปา">น้ำประปา</option>
      <option value="อื่นๆ">อื่นๆ</option>
    </select>
  </div>

  {#if q1 === "อื่นๆ"}
    <div class="card">
      <p>โปรดระบุแหล่งน้ำอื่นๆ</p>
      <input type="text" bind:value={q1Other} required>
    </div>
  {/if}

  <div class="card">
    <p>2. แหล่งน้ำผ่านการบำบัดก่อนใช้หรือไม่?</p>
    <label><input type="radio" bind:group={q2} value="เคยผ่านการบำบัด" required> เคยผ่านการบำบัด</label>
    <label><input type="radio" bind:group={q2} value="ไม่เคยผ่านการบำบัด"> ไม่เคยผ่านการบำบัด</label>
  </div>

  <div class="card">
    <p>3. อัปโหลดรูปภาพแหล่งน้ำ</p>

    {#if water.q3_file && !q3Preview}
      <p style="color:#555">ไฟล์เดิม: <strong>{water.q3_file}</strong></p>
    {/if}

    <input type="file" accept="image/*" on:change={handleFileChange}>

    {#if q3Preview}
      <img src={q3Preview} width="180" style="margin-top:6px;">
    {/if}
  </div>

  <div class="card">
    <p>4. แหล่งน้ำหลังเก็บเกี่ยวมาจากไหน?</p>
    <input type="text" bind:value={q4} required>
  </div>

  <div class="actions">
    <button type="submit">ส่งข้อมูล</button>
  </div>
</form>

<form method="POST" action="?/reset" style="margin-top:16px;">
  <button type="submit" class="reset">รีเซ็ตคำตอบ</button>
</form>


<!-- Modal -->
{#if showConfirmModal}
  <div class="modal-backdrop" on:click={closeModal}>
    <div class="modal" on:click|stopPropagation>
      <h3>ตรวจสอบข้อมูลก่อนส่ง</h3>
      <ul>
        <li>Q1: {submittedData.q1}</li>
        <li>Q2: {submittedData.q2}</li>
        <li>Q3: {submittedData.q3}</li>
        <li>Q4: {submittedData.q4}</li>
      </ul>
      <div class="modal-actions">
        <button on:click={closeModal}>แก้ไข</button>
        <button class="confirm" on:click={confirmSubmit}>ยืนยัน</button>
      </div>
    </div>
  </div>
{/if}

{#if showPopup}
  <div class="popup">{popupMessage}</div>
{/if}




<style>
.card {
  background: #fff;
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 14px;
  margin-bottom: 12px;
}

.actions button {
  background: #16a34a;
  color: white;
  padding: 10px 18px;
  border: none;
  border-radius: 8px;
  font-weight: bold;
  cursor: pointer;
}

.reset {
  background: #ef4444;
  color: white;
  padding: 10px 18px;
  border-radius: 8px;
  font-weight: bold;
  border: none;
  cursor: pointer;
}

.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal {
  background: white;
  padding: 20px;
  border-radius: 10px;
  width: 90%;
  max-width: 360px;
}

.confirm {
  background: #16a34a;
  color: white;
  padding: 8px 14px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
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
