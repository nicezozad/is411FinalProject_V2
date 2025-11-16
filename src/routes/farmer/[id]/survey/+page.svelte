<script>
  // @ts-nocheck
  import SurveyItem from '$lib/SurveyItem.svelte';
  import { aspects } from '$lib/survey.js';
  import { onMount } from 'svelte';

  export let data;

  let message = "";

  // -----------------------------
  // Popup logic — รันเมื่อหน้าโหลดจริง ๆ เท่านั้น
  // -----------------------------
  onMount(() => {
    const params = new URLSearchParams(window.location.search);

    const saved  = params.get("saved");
    const updated = params.get("updated");
    const reset = params.get("reset");

    if (saved === "register") {
      message = "ลงทะเบียนสำเร็จ";
    } else if (saved === "1") {
      message = "บันทึกข้อมูลสำเร็จ";
    }

    if (updated === "water") {
      message = "อัพเดตข้อมูลด้านน้ำสำเร็จ";
    } else if (updated === "soil") {
      message = "อัพเดตข้อมูลด้านดินสำเร็จ";
    }

    if (reset === "water") {
      message = "ล้างข้อมูลด้านน้ำสำเร็จ";
    } else if (reset === "soil") {
      message = "ล้างข้อมูลด้านดินสำเร็จ";
    }

    // ล้าง query ทิ้งเพื่อไม่ให้ popup ซ้ำ
    if (saved || updated || reset) {
      const url = new URL(window.location.href);
      url.searchParams.delete("saved");
      url.searchParams.delete("updated");
      url.searchParams.delete("reset");
      window.history.replaceState({}, "", url);
    }

    // ตั้งเวลาให้ popup หายไปเอง
    if (message) {
      setTimeout(() => message = "", 3000);
    }
  });
</script>

<section class="wrap">

  {#if message}
    <div class="alert">{message}</div>
  {/if}

  <h1>ประเมิน GAP ด้วยตนเอง</h1>
  <p class="subtitle">แบบสำรวจทั้ง 8 ด้าน</p>

  <section class="grid">
    {#each aspects as item}
      <SurveyItem {...item} farmerId={data.farmerId} />
    {/each}
  </section>
</section>

<style>
  .wrap { padding: 16px; }

  .alert {
    background: #d1fae5;
    color: #065f46;
    padding: 12px 16px;
    border-radius: 8px;
    border: 1px solid #6ee7b7;
    font-weight: 600;
    margin-bottom: 16px;
    animation: fadein 0.3s ease-out;
  }

  @keyframes fadein {
    from { opacity: 0; transform: translateY(-6px); }
    to { opacity: 1; transform: translateY(0); }
  }

  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
    gap: 14px;
  }

  .subtitle { color: #666; }
</style>
