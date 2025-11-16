<script>
// @ts-nocheck
  const { data } = $props();

  // -----------------------------
  // สร้าง state สำหรับข้อมูล form
  // -----------------------------
  let formData = $state({ ...data.personal });

  // error จาก backend
  let serverError = $state(data?.error || "");

  // error realtime ของแต่ละ field
  let errors = $state({
    firstname: "",
    lastname: "",
    phone_number: "",
    email: ""
  });

  // label ที่ใช้ในการ loop ฟอร์ม
  const labels = {
    user_type: "ประเภทผู้ใช้",
    prefix: "คำนำหน้า",
    email: "อีเมล",
    firstname: "ชื่อ",
    lastname: "นามสกุล",
    id_number: "หมายเลขบัตรประชาชน",
    idcard_file: "อัปโหลดรูปภาพบัตรประชาชน",
    birthday: "วันเกิด",
    address: "ที่อยู่",
    phone_number: "เบอร์โทรศัพท์"
  };

  // -----------------------------
  // ฟังก์ชัน validate realtime
  // -----------------------------
  function validate(field) {
    const v = formData[field]?.trim?.() ?? "";

    if (field === "firstname")
      errors.firstname = v.length < 2 ? "กรุณากรอกชื่อให้ถูกต้อง" : "";

    if (field === "lastname")
      errors.lastname = v.length < 2 ? "กรุณากรอกนามสกุลให้ถูกต้อง" : "";

    if (field === "phone_number")
      errors.phone_number = v.length < 9 ? "เบอร์โทรศัพท์ไม่ถูกต้อง" : "";

    if (field === "email")
      errors.email = !v.includes("@") ? "อีเมลไม่ถูกต้อง" : "";
  }

  // -----------------------------
  // Global form validation (Svelte 5)
  // -----------------------------
  const formValid = $derived(
    formData.firstname?.trim?.().length >= 2 &&
      formData.lastname?.trim?.().length >= 2 &&
      formData.phone_number?.trim?.().length >= 9 &&
      formData.email?.includes("@") &&
      formData.address?.trim?.().length > 0 &&
      formData.prefix?.trim?.().length > 0
  );

  function beforeSubmit(e) {
    Object.keys(errors).forEach((key) => validate(key));
    if (!formValid) e.preventDefault();
  }
</script>

<h1>แก้ไขข้อมูลส่วนตัว</h1>

{#if serverError}
  <p class="server-error">{serverError}</p>
{/if}

<form method="POST" class="profile" on:submit={beforeSubmit}>
  <fieldset class="card">
    <legend>ข้อมูลส่วนตัว</legend>

    {#each Object.entries(labels) as [key, label]}
      <div class="field">
        <label>{label}</label>

        {#if key === "user_type"}
          <select bind:value={formData[key]} name={key}>
            <option value="individual">เกษตรกร</option>
            <option value="group">นิติบุคคล</option>
          </select>

        {:else if key === "idcard_file"}
          <input type="file" name={key}
            on:change={(e) => (formData[key] = e.target.files[0]?.name || "")} />

        {:else if key === "birthday"}
          <input type="date" name={key} bind:value={formData[key]} />

        {:else if key === "email"}
          <input class:error={errors.email}
            type="email" name={key}
            bind:value={formData[key]}
            on:input={() => validate("email")} />

        {:else if key === "phone_number"}
          <input class:error={errors.phone_number}
            type="tel" name={key}
            bind:value={formData[key]}
            on:input={() => validate("phone_number")} />

        {:else if key === "firstname"}
          <input class:error={errors.firstname}
            type="text" name={key}
            bind:value={formData[key]}
            on:input={() => validate("firstname")} />

        {:else if key === "lastname"}
          <input class:error={errors.lastname}
            type="text" name={key}
            bind:value={formData[key]}
            on:input={() => validate("lastname")} />

        {:else}
          <input type="text" name={key} bind:value={formData[key]} />
        {/if}
      </div>

      {#if errors[key]}
        <p class="error">{errors[key]}</p>
      {/if}
    {/each}

    <div class="btn-row">
      <button type="submit" class="save" formaction="?/submit" disabled={!formValid}>
        บันทึก
      </button>
      <button type="button" class="cancel"
        on:click={() => (formData = { ...data.personal })}>
        ยกเลิก
      </button>
    </div>
  </fieldset>
</form>

<style>
  .profile { font-family: 'Prompt', sans-serif; }
  .server-error { color:#dc2626; margin-bottom:12px; }

  fieldset.card {
    background:#fff; border-radius:12px; box-shadow:0 3px 8px rgba(0,0,0,0.1);
    padding:20px; margin-bottom:20px; border:none;
  }

  legend { font-weight:700; font-size:1.2rem; color:#14532d; margin-bottom:16px; }

  .field { display:flex; gap:8px; align-items:center; margin-bottom:6px; }
  label { width:220px; font-weight:600; }

  input, select {
    flex:1;
    border:1px solid #d1d5db;
    padding:6px;
    border-radius:6px;
  }

  input.error {
    border-color:#dc2626;
    background:#fee2e2;
  }

  .error {
    color:#dc2626;
    font-size:0.85rem;
    margin:-4px 0 8px 226px;
  }

  .btn-row { margin-top:16px; display:flex; gap:10px; }

  .save {
    background:#16a34a; color:#fff; padding:8px 16px;
    border-radius:8px; font-weight:600; cursor:pointer; border:none;
  }
  .save:disabled { background:#9ca3af; cursor:not-allowed; }

  .cancel {
    background:#dc2626; color:white; padding:8px 16px;
    border-radius:8px; font-weight:600; cursor:pointer;
  }
</style>
