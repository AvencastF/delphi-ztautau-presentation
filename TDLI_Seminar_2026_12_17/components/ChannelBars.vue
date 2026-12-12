<script setup>
// Per reconstructed decay-pair class: share of events, ideal and effective pair analysing power, share of the sensitivity. Source: expected fit (decays slide table).
defineProps({ step: { type: Number, default: 99 } })
const rows = [
  ['\\pi\\,\\pi', 4, 1, 0.68, 18, 1], ['\\pi\\,\\rho', 10, 1, 0.60, 33, 1], ['\\rho\\,\\rho', 12, 1, 0.49, 27, 1],
  ['\\ell\\,\\pi', 15, 0.33, 0.24, 8, 0], ['\\ell\\,\\rho', 35, 0.33, 0.19, 12, 0], ['\\ell\\,\\ell', 23, 0.11, 0.09, 2, 0],
]
</script>

<template>
  <div class="cb">
    <div class="r hd"><span></span><span>share of events</span><span :class="{ off: step < 1 }">pair analysing power</span><span :class="{ off: step < 2 }">share of sensitivity</span></div>
    <div v-for="r in rows" :key="r[0]" class="r" :class="{ had: r[5] }">
      <span class="nm"><LaTeX :formula="r[0]" /></span>
      <span class="b ev"><u :style="{ width: r[1] * 2.3 + 'px' }"></u><b>{{ r[1] }}%</b></span>
      <span class="b ka" :class="{ off: step < 1 }"><span class="tr"><i :style="{ width: r[2] * 100 + '%' }"></i><u :style="{ width: r[3] * 100 + '%' }"></u></span><b>{{ r[3].toFixed(2) }}</b><em>of {{ r[2] === 1 ? '1' : r[2].toFixed(2) }}</em></span>
      <span class="b se" :class="{ off: step < 2 }"><u :style="{ width: r[4] * 2.3 + 'px' }"></u><b>{{ r[4] }}%</b></span>
    </div>
    <p class="cap" :class="{ off: step < 1 }"><i class="k1"></i> ideal <i class="k2"></i> effective, after detector and reconstruction · <LaTeX formula="\ell=e,\mu" /></p>
  </div>
</template>

<style scoped>
.r { display:grid; grid-template-columns:44px 124px minmax(0, 1fr) 124px; column-gap:16px; align-items:center; height:42px; border-bottom:1px solid color-mix(in srgb, var(--model-muted) 22%, transparent); }
.r.hd { height:26px; font-size:11.5px; font-weight:700; letter-spacing:.05em; text-transform:uppercase; color:var(--model-muted); border-bottom:1.5px solid var(--model-fg); white-space:nowrap; }
.nm { font-size:18px; color:var(--ink); } .off { opacity:.06; } .r > span, .cap { transition:opacity .45s; }
.b { display:flex; align-items:center; gap:8px; min-width:0; white-space:nowrap; }
.b u { display:block; height:14px; border-radius:2px; text-decoration:none; background:color-mix(in srgb, var(--model-muted) 55%, transparent); }
.b b { font-size:14px; font-weight:600; color:var(--model-fg); font-variant-numeric:tabular-nums; }
.se u { background:var(--model-accent); } .se b { color:var(--model-accent); font-weight:700; } .r:not(.had) .se u { background:color-mix(in srgb, var(--model-accent) 45%, transparent); }
.tr { position:relative; flex:1; height:16px; min-width:0; }
.tr i { position:absolute; left:0; top:0; height:14px; border:1.4px dashed var(--task-cls); border-radius:2px; box-sizing:border-box; }
.tr u { position:absolute; left:0; top:0; height:14px; background:var(--task-cls); }
.ka b { color:var(--task-cls); font-weight:700; } .ka em { font-style:normal; font-size:11.5px; color:var(--model-muted); width:44px; }
.cap { margin:8px 0 0; font-size:12px; color:var(--model-muted); white-space:nowrap; }
.cap i { display:inline-block; width:18px; height:10px; margin-right:5px; vertical-align:-1px; border-radius:2px; box-sizing:border-box; } .cap .k1 { border:1.4px dashed var(--task-cls); } .cap .k2 { margin-left:12px; background:var(--task-cls); }
</style>
