<script setup>
// Spin-prior test: neutrino model trained on three samples, expected uncertainties of the fit. Source: Ztautau_20261208.pptx, bias-test slides.
defineProps({ step: { type: Number, default: 99 } })
const rows = [
  { n: 'KKMC', d: 'Standard Model spin', role: 'nominal', c: 'SM', s: [0.053, 0.057, 0.054] },
  { n: 'Pythia 8', d: 'Standard Model spin', role: 'control: the generator', c: 'SM', s: [0.053, 0.057, 0.054] },
  { n: 'Pythia 8', d: 'spin correlations off', role: 'test: no spin', c: 'all 15 = 0', s: [0.053, 0.057, 0.055], off: 1 },
]
const obs = ['C_{nn}', 'C_{rr}', 'C_{kk}']
</script>

<template>
  <div class="sp">
    <div class="r hd"><span>neutrino model trained on</span><span>role</span><span>spin in training</span><span v-for="o in obs" :key="o" :class="{ off: step < 2 }">expected <LaTeX :formula="'\\sigma(' + o + ')'" /></span></div>
    <div v-for="(r, i) in rows" :key="i" class="r" :class="{ hot: r.off, off: step < (r.off ? 1 : 0) }">
      <span class="nm"><b>{{ r.n }}</b><small>{{ r.d }}</small></span>
      <span class="rl">{{ r.role }}</span><span class="cv" :class="{ zero: r.off }">{{ r.c }}</span>
      <span v-for="(v, j) in r.s" :key="j" class="bar" :class="{ off: step < 2 }"><u :style="{ width: v * 1050 + 'px' }"></u><b>{{ v.toFixed(3) }}</b></span>
    </div>
  </div>
</template>

<style scoped>
.r { display:grid; grid-template-columns:minmax(0, 1.05fr) minmax(0, 1.05fr) minmax(0, 1fr) repeat(3, minmax(0, .9fr)); column-gap:12px; align-items:center; height:50px; border-bottom:1px solid color-mix(in srgb, var(--model-muted) 22%, transparent); transition:opacity .45s; }
.r.hd { height:26px; font-size:11.5px; font-weight:700; color:var(--model-muted); border-bottom:1.5px solid var(--model-fg); white-space:nowrap; }
.r > span { transition:opacity .45s; } .off { opacity:.06; }
.nm b { display:block; font-size:15.5px; line-height:1.2; color:var(--ink); } .nm small { display:block; font-size:11.8px; color:var(--model-muted); white-space:nowrap; }
.hot .nm b, .hot .nm small { color:var(--model-accent); }
.rl { font-size:13.5px; color:var(--model-fg); white-space:nowrap; } .hot .rl { color:var(--model-accent); font-weight:700; }
.cv { font-size:16px; white-space:nowrap; font-weight:700; color:var(--model-fg); font-variant-numeric:tabular-nums; } .cv.zero { color:var(--model-accent); }
.bar { display:flex; align-items:center; gap:8px; white-space:nowrap; }
.bar u { display:block; height:16px; border-radius:2px; text-decoration:none; background:var(--task-cls); } .hot .bar u { background:var(--model-accent); }
.bar b { font-size:14px; font-weight:700; color:var(--model-fg); font-variant-numeric:tabular-nums; }
</style>
