<script setup>
// Expected statistical uncertainty on C_TT and C_TN for four reconstructions of the same events (expected fits, statistics only).
// Source: docs/IMPROVEMENT_DECOMPOSITION_20261211.md, section 5 (rows a, b, c, e); final_results/rho_analyser_study_20261211/ladder.json
const rows = [
  { n: 'Classical', d: 'visible τ axis, ρ direction only', tt: 0.137, tn: 0.141, g: '' },
  { n: '+ full ρ polarimeter', d: 'π± and π⁰ used separately', tt: 0.071, tn: 0.076, g: '×3.75' },
  { n: '+ EveNet τ frame', d: 'one solution per event', tt: 0.056, tn: 0.059, g: '×1.58', nw: 1 },
  { n: '+ 16 solutions', d: 'nominal analysis', tt: 0.047, tn: 0.049, g: '×1.41', nw: 1 },
]
</script>

<template>
  <div class="st">
    <div class="r hd"><span>same events, Exp. stat. only</span><span><LaTeX formula="\sigma(C_{TT})" /></span><span><LaTeX formula="\sigma(C_{TN})" /></span><span><LaTeX formula="1/\sigma^2" /></span></div>
    <div v-for="r in rows" :key="r.n" class="r" :class="{ nw: r.nw }">
      <span class="n"><b>{{ r.n }}</b><small>{{ r.d }}</small></span>
      <span class="c"><u :style="{ width: r.tt / 0.15 * 46 + 'px' }"></u><b>{{ r.tt.toFixed(3) }}</b></span>
      <span class="c"><u :style="{ width: r.tn / 0.15 * 46 + 'px' }"></u><b>{{ r.tn.toFixed(3) }}</b></span>
      <span class="g">{{ r.g }}</span>
    </div>
  </div>
</template>

<style scoped>
.r { display:grid; grid-template-columns:minmax(0, 1.5fr) 92px 92px 44px; column-gap:8px; align-items:center; height:44px; border-bottom:1px solid color-mix(in srgb, var(--model-muted) 22%, transparent); white-space:nowrap; }
.r.hd { height:26px; font-size:11.5px; font-weight:700; color:var(--model-muted); border-bottom:1.5px solid var(--model-fg); }
.n b { display:block; font-size:14px; line-height:1.2; color:var(--ink); } .n small { display:block; font-size:11px; color:var(--model-muted); }
.c { display:flex; align-items:center; gap:6px; } .c u { display:block; height:12px; border-radius:2px; text-decoration:none; background:color-mix(in srgb, var(--model-accent) 55%, transparent); }
.nw .c u { background:var(--task-cls); } .c b { font-size:13.5px; font-weight:700; color:var(--model-fg); font-variant-numeric:tabular-nums; }
.nw .n b, .nw .c b { color:var(--task-cls); } .g { font-size:13.5px; font-weight:700; color:var(--model-accent); text-align:right; }
</style>
