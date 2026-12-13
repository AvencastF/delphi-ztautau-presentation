<script setup>
// Systematic uncertainty per group, in units of the statistical uncertainty. Numbers as on the previous table of this slide.
const cols = ['C_{TT}', 'W', '2\\sqrt{m_1+m_2}']
const rows = [
  ['MC statistics', 0.15, 0.15, 0.15], ['τ decay modelling', 0.14, 0.19, 0.18], ['Decay-mode migration', 0.06, 0.07, 0.06],
  ['Detector calibration', 0.05, 0.07, 0.06], ['Particle identification', 0.02, 0.04, 0.05], ['External inputs', 0.05, 0.04, 0.02],
  ['Backgrounds, BR', 0.01, 0.02, 0.02], ['Total systematic', 0.22, 0.27, 0.25], ['Data statistics', 1, 1, 1],
]
</script>

<template>
  <div class="sb">
    <div class="r hd"><span>uncertainty / σ(stat.)</span><span v-for="c in cols" :key="c"><LaTeX :formula="c" /></span></div>
    <div v-for="(r, i) in rows" :key="i" class="r" :class="{ lead: i < 2, tot: i === rows.length - 2, stat: i === rows.length - 1 }">
      <span class="n">{{ r[0] }}</span>
      <span v-for="j in [1, 2, 3]" :key="j" class="c"><u :style="{ width: r[j] * 62 + 'px' }"></u><b>{{ r[j].toFixed(2) }}</b></span>
    </div>
  </div>
</template>

<style scoped>
.r { display:grid; grid-template-columns:minmax(0, 1.6fr) repeat(3, minmax(0, 1fr)); column-gap:10px; align-items:center; height:37px; border-bottom:1px solid color-mix(in srgb, var(--model-muted) 22%, transparent); white-space:nowrap; }
.r.hd { height:30px; font-size:12px; font-weight:700; color:var(--model-muted); border-bottom:1.5px solid var(--model-fg); }
.n { font-size:14.5px; color:var(--model-fg); } .lead .n { font-weight:700; color:var(--model-accent); } .tot .n { font-weight:700; color:var(--ink); }
.c { display:flex; align-items:center; gap:7px; } .c u { display:block; height:13px; border-radius:2px; text-decoration:none; background:color-mix(in srgb, var(--task-cls) 55%, transparent); }
.lead .c u { background:var(--model-accent); } .tot .c u { background:var(--task-cls); }
.c b { font-size:14px; font-weight:700; color:var(--model-fg); font-variant-numeric:tabular-nums; } .tot { border-top:1.5px solid var(--model-fg); } .stat .n { font-weight:700; color:var(--ink); } .stat .c u { background:var(--model-fg); opacity:.55; }
</style>
