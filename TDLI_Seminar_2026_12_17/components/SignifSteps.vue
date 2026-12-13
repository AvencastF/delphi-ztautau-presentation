<script setup>
// Expected significance of the entanglement witness and of the optimal CHSH for four reconstructions of the same events
// (expected fits, statistics only, linear significance). Source: docs/IMPROVEMENT_DECOMPOSITION_20261211.md, section 5, rows a, b, c, e.
defineProps({ step: { type: Number, default: 99 } })
const rows = [
  { n: 'Classical', d: 'visible τ axis, ρ direction only', w: 3.9, c: null },
  { n: '+ full ρ polarimeter', d: 'π± and π⁰ used separately', w: 10.8, c: 3.1 },
  { n: '+ EveNet τ frame', d: 'one solution per event', w: 14.1, c: 4.2, nw: 1 },
  { n: '+ 16 solutions', d: 'nominal analysis', w: 16.6, c: 4.9, nw: 1 },
]
const WM = 18, CM = 6
</script>

<template>
  <div class="ss">
    <div class="r hd"><span>same events, Exp., stat. only</span><span>entanglement witness</span><span>optimal CHSH</span></div>
    <div v-for="(r, i) in rows" :key="r.n" class="r" :class="{ nw: r.nw, off: i > step }">
      <span class="n"><b>{{ r.n }}</b><small>{{ r.d }}</small></span>
      <span class="c"><span class="t"><i class="five" :style="{ left: 5 / WM * 100 + '%' }"></i><u :style="{ width: r.w / WM * 100 + '%' }"></u></span><b>{{ r.w.toFixed(1) }}σ</b></span>
      <span class="c"><span class="t"><i class="five" :style="{ left: 5 / CM * 100 + '%' }"></i><u v-if="r.c" :style="{ width: r.c / CM * 100 + '%' }"></u></span><b :class="{ none: !r.c }">{{ r.c ? r.c.toFixed(1) + 'σ' : 'no sensitivity' }}</b></span>
    </div>
    <div class="r ft"><span></span><span>dashed line: 5σ</span><span>dashed line: 5σ</span></div>
  </div>
</template>

<style scoped>
.r { display:grid; grid-template-columns:minmax(0, .8fr) minmax(0, 1fr) minmax(0, 1fr); column-gap:26px; align-items:center; height:52px; border-bottom:1px solid color-mix(in srgb, var(--model-muted) 22%, transparent); white-space:nowrap; transition:opacity .4s; }
.r.off { opacity:.08; }
.r.hd { height:28px; font-size:12px; font-weight:700; letter-spacing:.04em; text-transform:uppercase; color:var(--model-muted); border-bottom:1.5px solid var(--model-fg); }
.r.ft { height:22px; border:0; font-size:11px; color:var(--model-muted); }
.n b { display:block; font-size:16px; line-height:1.25; color:var(--ink); } .n small { display:block; font-size:11.8px; color:var(--model-muted); } .nw .n b { color:var(--task-cls); }
.c { display:flex; align-items:center; gap:10px; } .t { position:relative; flex:1; height:36px; }
.t u { position:absolute; left:0; top:10px; height:16px; border-radius:2px; background:color-mix(in srgb, var(--model-accent) 55%, transparent); } .nw .t u { background:var(--task-cls); }
.five { position:absolute; top:0; bottom:0; width:0; border-left:1.5px dashed var(--model-fg); opacity:.55; }
.c > b { width:104px; font-size:17px; font-weight:700; color:var(--model-fg); font-variant-numeric:tabular-nums; } .nw .c > b { color:var(--task-cls); } .c > b.none { font-size:13px; font-weight:500; color:var(--model-muted); }
</style>
