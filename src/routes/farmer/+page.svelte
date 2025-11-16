<script>
  import SurveyItem from '$lib/SurveyItem.svelte';
  import { aspects } from '$lib/survey.js';

  export let data; // <-- มี farmerId แล้ว
</script>

<h1>รายชื่อเกษตรกร</h1>

<div class="grid">
  {#each data.farmers as f}
    <div class="card">
      <h2>{f.name}</h2>
      <p>ที่อยู่: {f.province}</p>

      <div class="actions">
        <a class="btn blue" href={`/farmer/${f.id}/survey`}>ดูแบบประเมิน</a>
        <a class="btn green" href={`/farmer/${f.id}/profile`}>ข้อมูลส่วนตัว</a>
      </div>
    </div>
  {/each}
</div>

<style>
  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 16px;
  }

  .card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #ddd;
  }

  .actions {
    display: flex;
    gap: 10px;
    margin-top: 10px;
  }

  .btn {
    padding: 6px 12px;
    border-radius: 6px;
    text-decoration: none;
    color: white;
    font-weight: bold;
  }

  .blue { background: #2563eb; }
  .green { background: #16a34a; }
</style>
