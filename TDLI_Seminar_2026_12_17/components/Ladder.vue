<script setup>
// Horizontal bars of an uncertainty that shrinks step by step. rows: { name, sub, v, txt, tone }
const props = defineProps({ rows: Array, max: Number, step: { type: Number, default: 99 }, unit: { type: String, default: '' } })
</script>

<template>
  <div class="ladder">
    <div v-for="(r, i) in rows" :key="r.name" class="row" :class="[r.tone, { off: i > step }]">
      <span class="n"><b>{{ r.name }}</b><small>{{ r.sub }}</small></span>
      <span class="track"><i :style="{ width: r.v / max * 100 + '%' }"></i></span>
      <span class="v">{{ r.txt }}</span>
      <span class="z">{{ r.z }}</span>
    </div>
  </div>
</template>

<style scoped>
.row { display:grid; grid-template-columns:300px minmax(0, 1fr) 62px 60px; gap:14px; align-items:center; height:62px; border-top:1px solid var(--model-line); transition:opacity .45s; }
.row.off { opacity:.1; }
.n b { display:block; font-size:15.5px; font-weight:650; color:var(--model-fg); line-height:1.15; }
.n small { display:block; font-size:12px; color:var(--model-muted); line-height:1.25; }
.track { display:block; height:16px; }
.track i { display:block; height:100%; border-radius:3px; background:var(--model-muted); opacity:.55; }
.v { font-size:19px; font-weight:700; font-variant-numeric:tabular-nums; color:var(--model-fg); text-align:right; }
.z { font-size:15px; font-weight:600; font-variant-numeric:tabular-nums; color:var(--model-muted); text-align:right; }
.old .track i { background:var(--model-accent); opacity:.6; }
.new .track i { background:var(--task-cls); opacity:1; } .new .v, .new .z { color:var(--task-cls); }
</style>
