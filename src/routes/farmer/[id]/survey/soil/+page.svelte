<script>
// @ts-nocheck
export let data;
export let form;

// ---------- โหลดข้อมูลเดิม ----------
const soil = data.soil || {};

// ---------- ตัวแปรฟอร์ม ----------
let q1 = form?.q1 ?? soil.q1 ?? "";
let q2 = form?.q2 ?? soil.q2 ?? "";
let q3 = form?.q3 ?? soil.q3 ?? "";
let q4 = form?.q4 ?? soil.q4 ?? "";
let q5 = form?.q5 ?? soil.q5 ?? "";

let q6File = null;
let q6FileName = soil.q6_file || "";
let q6Preview = "";

// popup & modal
let showConfirmModal = false;
let submittedData = null;
let serverError = form?.error || "";

let popupMessage = "";
let showPopup = false;

if (typeof window !== "undefined") {
  const params = new URLSearchParams(window.location.search);

  if (params.get("saved") === "1") {
    popupMessage = "บันทึกข้อมูลสำเร็จ";
    showPopup = true;
  }

  if (params.get("reset") === "1") {
    popupMessage = "รีเซ็ตคำตอบสำเร็จ";
    showPopup = true;
  }

  if (showPopup) {
    history.replaceState(null, "", window.location.pathname);
    setTimeout(() => (showPopup = false), 2500);
  }
}

// ---------- เปลี่ยนไฟล์ ----------
function handleFileChange(e) {
  const file = e.target.files?.[0];
  if (!file) return;

  q6File = file;
  q6FileName = file.name;
  q6Preview = URL.createObjectURL(file);
}

// ---------- ขั้นตอนส่ง ----------
function handleSubmit(e) {
  e.preventDefault();

  submittedData = {
    q1,
    q2,
    q3,
    q4,
    q5,
    q6: q6FileName
  };

  showConfirmModal = true;
}

// ---------- ยืนยันส่ง ----------
async function confirmSubmit() {
  showConfirmModal = false;

  const fd = new FormData();
  fd.append("q1", q1);
  fd.append("q2", q2);
  fd.append("q3", q3);
  fd.append("q4", q4);
  fd.append("q5", q5);

  if (q6File) fd.append("q6", q6File);

  const res = await fetch("?/submit", {
    method: "POST",
    body: fd
  });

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

<h1>🌱 แบบประเมินการจัดการที่ดิน</h1>

{#if serverError}
  <p style="color:#b91c1c;">{serverError}</p>
{/if}

<form on:submit={handleSubmit} enctype="multipart/form-data">

  <!-- Q1 -->
  <div class="card">
    <p>1. พื้นที่เพาะปลูกไม่เสี่ยงต่อการปนเปื้อน?</p>
    <label><input type="radio" bind:group={q1} value="เสี่ยง" required> เสี่ยง</label>
    <label><input type="radio" bind:group={q1} value="ไม่เสี่ยง"> ไม่เสี่ยง</label>
    <label><input type="radio" bind:group={q1} value="ไม่ทราบ"> ไม่ทราบ</label>
  </div>

  <!-- Q2 -->
  <div class="card">
    <p>2. มีการบำบัดดินให้อยู่ในระดับปลอดภัย?</p>
    <label><input type="radio" bind:group={q2} value="มี" required> มี</label>
    <label><input type="radio" bind:group={q2} value="ไม่มี"> ไม่มี</label>
  </div>

  <!-- Q3 -->
  <div class="card">
    <p>3. พื้นที่ปลูกเป็นไปตามกฎหมาย?</p>
    <label><input type="radio" bind:group={q3} value="มี" required> มี</label>
    <label><input type="radio" bind:group={q3} value="ไม่มี"> ไม่มี</label>
  </div>

  <!-- Q4 -->
  <div class="card">
    <p>4. มีการเก็บตัวอย่างดินตรวจวิเคราะห์?</p>
    <label><input type="radio" bind:group={q4} value="มี" required> มี</label>
    <label><input type="radio" bind:group={q4} value="ไม่มี"> ไม่มี</label>
  </div>

  <!-- Q5 -->
  <div class="card">
    <p>5. มีมาตรการป้องกันสิ่งแวดล้อม?</p>
    <label><input type="radio" bind:group={q5} value="มี" required> มี</label>
    <label><input type="radio" bind:group={q5} value="ไม่มี"> ไม่มี</label>
  </div>

  <!-- Q6 -->
  <div class="card">
    <p>6. แนบรูปผังแปลง</p>

    {#if soil.q6_file && !q6Preview}
      <p style="color:#555;">ไฟล์เดิม: <strong>{soil.q6_file}</strong></p>
    {/if}

    <input type="file" accept="image/*" on:change={handleFileChange}>

    {#if q6Preview}
      <img src={q6Preview} width="180" style="margin-top:6px;">
    {/if}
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
        <li>Q1: {q1}</li>
        <li>Q2: {q2}</li>
        <li>Q3: {q3}</li>
        <li>Q4: {q4}</li>
        <li>Q5: {q5}</li>
        <li>ไฟล์: {q6FileName}</li>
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
  background: white;
  border: 1px solid #ddd;
  padding: 14px;
  border-radius: 8px;
  margin-bottom: 12px;
}

.actions button {
  background: #16a34a;
  color: white;
  padding: 10px 18px;
  border-radius: 8px;
  border: none;
  cursor: pointer;
  font-weight: bold;
}

.reset {
  background: #ef4444;
  color: white;
  padding: 10px 18px;
  border-radius: 8px;
  border: none;
  cursor: pointer;
  font-weight: bold;
}

.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 50;
}

.modal {
  background: white;
  padding: 20px;
  border-radius: 10px;
  width: 90%;
  max-width: 360px;
}

.popup {
  position: fixed;
  bottom: 20px;
  right: 20px;
  background: #16a34a;
  color: white;
  padding: 14px 22px;
  border-radius: 8px;
  font-weight: bold;
  box-shadow: 0 4px 12px rgba(0,0,0,0.2);
}
</style>
