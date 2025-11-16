<script>
// @ts-nocheck

// รับ form จาก server action ด้วย $props()
const { form } = $props();

// server error จาก action
let serverError = $state(form?.error || "");

// ฟอร์มข้อมูล
let data = $state({
  user_type: "",
  prefix: "",
  firstname: "",
  lastname: "",
  id_number: "",
  phone_number: "",
  email: "",
  idcard_file: "",
  birthday: "",
  address: "",
  durian_type: "",
  durian_other: ""
});

// error realtime
let errors = $state({});

// validate ทีละ field
function validate(field) {
  const v = data[field]?.trim?.() ?? "";

  if (field === "firstname")
    errors.firstname = v.length < 2 ? "ชื่อไม่ถูกต้อง" : "";

  if (field === "lastname")
    errors.lastname = v.length < 2 ? "นามสกุลไม่ถูกต้อง" : "";

  if (field === "id_number")
    errors.id_number = v.length !== 13 ? "เลขบัตรต้อง 13 หลัก" : "";

  if (field === "phone_number")
    errors.phone_number = v.length !== 10 ? "เบอร์โทรต้อง 10 หลัก" : "";

  if (field === "email")
    errors.email = !v.includes("@") ? "อีเมลไม่ถูกต้อง" : "";
}

// form valid summary
const formValid = $derived(
  data.firstname.trim().length >= 2 &&
    data.lastname.trim().length >= 2 &&
    data.id_number.length === 13 &&
    data.phone_number.length === 10 &&
    data.email.includes("@") &&
    data.address.trim().length > 0 &&
    data.user_type &&
    data.prefix &&
    data.durian_type
);

// ก่อน submit ให้ validate ทั้งหมดก่อน
function beforeSubmit(e) {
  Object.keys(data).forEach(validate);
  if (!formValid) e.preventDefault();
}
</script>

<h1>ลงทะเบียนเกษตรกร</h1>

{#if serverError}
  <p class="error">{serverError}</p>
{/if}

<form method="POST" action="?/register" on:submit={beforeSubmit}>
  <div class="card">

    <label>ประเภทผู้ใช้</label>
    <select name="user_type" bind:value={data.user_type}>
      <option value="">-- เลือก --</option>
      <option value="เกษตรกร">เกษตรกร</option>
      <option value="นิติบุคคล">นิติบุคคล</option>
    </select>

    <label>คำนำหน้า</label>
    <select name="prefix" bind:value={data.prefix}>
      <option value="">-- เลือก --</option>
      <option value="นาย">นาย</option>
      <option value="นาง">นาง</option>
      <option value="นางสาว">นางสาว</option>
    </select>

    <label>ชื่อ</label>
    <input
      type="text"
      name="firstname"
      bind:value={data.firstname}
      on:input={() => validate("firstname")}
    />
    {#if errors.firstname}<p class="error">{errors.firstname}</p>{/if}

    <label>นามสกุล</label>
    <input
      type="text"
      name="lastname"
      bind:value={data.lastname}
      on:input={() => validate("lastname")}
    />
    {#if errors.lastname}<p class="error">{errors.lastname}</p>{/if}

    <label>เลขบัตรประชาชน</label>
    <input
      type="text"
      name="id_number"
      maxlength="13"
      bind:value={data.id_number}
      on:input={() => validate("id_number")}
    />
    {#if errors.id_number}<p class="error">{errors.id_number}</p>{/if}

    <label>อีเมล</label>
    <input
      type="email"
      name="email"
      bind:value={data.email}
      on:input={() => validate("email")}
    />
    {#if errors.email}<p class="error">{errors.email}</p>{/if}

    <label>เบอร์โทรศัพท์</label>
    <input
      type="tel"
      name="phone_number"
      bind:value={data.phone_number}
      on:input={() => validate("phone_number")}
    />
    {#if errors.phone_number}<p class="error">{errors.phone_number}</p>{/if}

    <label>วันเกิด</label>
    <input type="date" name="birthday" bind:value={data.birthday} />

    <label>ที่อยู่</label>
    <textarea name="address" bind:value={data.address}></textarea>

    <label>พันธุ์ทุเรียน</label>
    <select name="durian_type" bind:value={data.durian_type}>
      <option value="">-- เลือก --</option>
      <option value="หมอนทอง">หมอนทอง</option>
      <option value="ก้านยาว">ก้านยาว</option>
      <option value="ชะนี">ชะนี</option>
      <option value="พวงมณี">พวงมณี</option>
      <option value="อื่นๆ">อื่นๆ</option>
    </select>

    {#if data.durian_type === "อื่นๆ"}
      <label>ระบุพันธุ์อื่นๆ</label>
      <input type="text" name="durian_other" bind:value={data.durian_other} />
    {/if}

    <button type="submit" disabled={!formValid}>ลงทะเบียน</button>
  </div>
</form>

<style>
.card {
  background: white;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 3px 8px rgba(0, 0, 0, 0.1);
}
label {
  font-weight: 600;
  margin-top: 10px;
  display: block;
}
input,
select,
textarea {
  width: 100%;
  padding: 6px;
  border: 1px solid #ccc;
  border-radius: 6px;
}
button {
  margin-top: 16px;
  padding: 10px 16px;
  background: #16a34a;
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
}
button:disabled {
  background: #9ca3af;
}
.error {
  color: #dc2626;
  font-size: 0.85rem;
}
</style>
