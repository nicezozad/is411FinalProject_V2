<script>
  // @ts-nocheck
  import { goto } from '$app/navigation';
  export let data;

  // Label แสดงผล
  const labels = {
    personal: {
      user_type: 'ประเภทผู้ใช้',
      prefix: 'คำนำหน้า',
      firstname: 'ชื่อ',
      lastname: 'นามสกุล',
      id_number: 'หมายเลขบัตรประชาชน',
      idcard_file: 'รูปบัตรประชาชน',
      birthday: 'วันเกิด',
      address: 'ที่อยู่',
      phone_number: 'เบอร์โทรศัพท์',
      email: 'อีเมล'
    },
    durian: {
      durian_type: "พันธุ์ทุเรียน",
      durian_age: 'อายุทุเรียน (ปี)',
      tree_count: 'จำนวนต้น',
      flowering_startdate: "วันที่เริ่มออกดอก",
      harvest_month: "เดือนที่จะเก็บเกี่ยว",
      weight_expected: "คาดว่าผลผลิต (กก.)"
    },
    farm: { location: 'ที่ตั้งแปลงเพาะปลูก' },
    titledeed: {
      titledeed_num: 'เลขที่โฉนดที่ดิน',
      titledeed_file: 'ไฟล์แนบ'
    }
  };

  function displayUserType(v) {
    if (!v) return "-";
    if (v === "individual") return "เกษตรกร";
    if (v === "group") return "นิติบุคคล";
    if (v === "company") return "นิติบุคคล / บริษัท";
    return v;
  }
</script>

{#if data.saved}
  <div class="success">บันทึกสำเร็จ</div>
{/if}

<h1>ข้อมูลส่วนตัวเกษตรกร</h1>

<!-- PERSONAL -->
<fieldset class="card">
  <legend>
    ข้อมูลส่วนตัว
    <button
      type="button"
      on:click={() => goto(`/farmer/${data.farmerId}/profile/personal`)}
    >
      ✏️
    </button>
  </legend>

  {#if data.personal}
    {#each Object.entries(labels.personal) as [key, label]}
      <div class="field">
        <label>{label}</label>

        {#if key === 'user_type'}
          <span class="value">{displayUserType(data.personal[key])}</span>

        {:else if key === 'idcard_file'}
          {#if data.personal[key]}
            <a href={data.personal[key]} target="_blank">ดูไฟล์</a>
          {:else}
            <span>-</span>
          {/if}

        {:else}
          <span class="value">{data.personal[key] || '-'}</span>
        {/if}
      </div>
    {/each}
  {:else}
    <p style="color:red">ยังไม่มีข้อมูลส่วนตัว</p>
  {/if}
</fieldset>

<!-- DURIAN -->
<fieldset class="card">
  <legend>
    ข้อมูลทุเรียน
    <button
      type="button"
      on:click={() => goto(`/farmer/${data.farmerId}/profile/durian`)}
    >
      ✏️
    </button>
  </legend>

  {#if data.durian}
    <!-- พันธุ์ทุเรียน -->
    <div class="field">
      <label>พันธุ์ทุเรียน</label>
      <span class="value">{data.durian.durian_type || '-'}</span>
    </div>

    {#if data.durian.durian_type === "อื่นๆ"}
      <div class="field">
        <label>พันธุ์อื่น ๆ</label>
        <span class="value">{data.durian.durian_other || '-'}</span>
      </div>
    {/if}

    <!-- อายุทุเรียน -->
    <div class="field">
      <label>อายุทุเรียน (ปี)</label>
      <span class="value">{data.durian.durian_age ?? '-'}</span>
    </div>

    <!-- จำนวนต้น -->
    <div class="field">
      <label>จำนวนต้น</label>
      <span class="value">{data.durian.tree_count ?? '-'}</span>
    </div>

    <!-- วันที่เริ่มออกดอก -->
    <div class="field">
      <label>วันที่เริ่มออกดอก</label>
      <span class="value">
        {data.durian.flowering_startdate || '-'}
      </span>
    </div>

    <!-- เดือนเก็บเกี่ยว -->
    <div class="field">
      <label>คาดว่าจะเก็บเกี่ยวเดือน</label>
      <span class="value">{data.durian.harvest_month || '-'}</span>
    </div>

    <!-- ผลผลิตที่คาดว่าจะได้รับ -->
    <div class="field">
      <label>ผลผลิตที่คาดว่าจะได้รับ (กก.)</label>
      <span class="value">
        {data.durian.weight_expected ?? '-'}
      </span>
    </div>

  {:else}
    <p style="color:red">ยังไม่มีข้อมูลทุเรียน</p>
  {/if}
</fieldset>



<!-- FARM -->
<fieldset class="card">
  <legend>
    ข้อมูลแปลงเพาะปลูก
    <button
      type="button"
      on:click={() => goto(`/farmer/${data.farmerId}/profile/farm`)}
    >
      ✏️
    </button>
  </legend>

  {#if data.farm}
    <div class="field">
      <label>{labels.farm.location}</label>
      <a href={data.farm.location} class="map-link" target="_blank">
        {data.farm.location}
      </a>
    </div>
  {:else}
    <p style="color:red">ยังไม่มีข้อมูลแปลงเพาะปลูก</p>
  {/if}
</fieldset>

<!-- TITLE DEED -->
<fieldset class="card">
  <legend>
    หลักฐานการใช้ที่ดิน
    <button
      type="button"
      on:click={() => goto(`/farmer/${data.farmerId}/profile/titledeed`)}
    >
      ✏️
    </button>
  </legend>

  {#if data.titledeed}
    {#each Object.entries(labels.titledeed) as [key, label]}
      <div class="field">
        <label>{label}</label>

        {#if key === 'titledeed_file'}
          {#if data.titledeed[key]}
            <a href={data.titledeed[key]} target="_blank">ดูไฟล์</a>
          {:else}
            <span>-</span>
          {/if}
        {:else}
          <span class="value">{data.titledeed[key] || '-'}</span>
        {/if}
      </div>
    {/each}
  {:else}
    <p style="color:red">ยังไม่มีข้อมูลโฉนด</p>
  {/if}
</fieldset>

<style>
  .success {
    background: #d1fae5;
    border: 1px solid #10b981;
    color: #065f46;
    padding: 10px 14px;
    border-radius: 8px;
    margin-bottom: 16px;
    font-weight: 600;
  }

  h1 { color: #010b05; margin-bottom: 16px; }

  fieldset.card {
    background: #fff;
    border-radius: 12px;
    box-shadow: 0 3px 8px rgba(0,0,0,0.1);
    padding: 20px;
    margin-bottom: 20px;
    border: none;
  }

  legend {
    font-weight: 700;
    font-size: 1.2rem;
    color: #14532d;
    margin-bottom: 10px;
    display: flex;
    gap: 10px;
    align-items: center;
  }

  .field { display: flex; gap: 8px; margin-bottom: 8px; }
  label { width: 220px; font-weight: 600; }
  .value {
    flex: 1;
    background-color: #f3f4f6;
    padding: 6px;
    border-radius: 6px;
    border: 1px solid #d1d5db;
  }

  button {
    border: none;
    background: #e2e8f0;
    padding: 4px 8px;
    border-radius: 6px;
    cursor: pointer;
  }

  .map-link { color: #2563eb; text-decoration: underline; }
</style>
