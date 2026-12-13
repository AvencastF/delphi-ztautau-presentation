<script setup>
// (observed - SM reference) / (total uncertainty of the measurement and uncertainty of the reference, in quadrature), 15 coefficients. Numbers: data/summary.json.
import numbers from '../data/summary.json'
const rows = numbers.coefficients.flatMap(g => g.rows).map(r => ({
  f: r.name.replace(/^B_A(.)$/, 'B^+_$1').replace(/^B_B(.)$/, 'B^-_$1').replace(/^C_(..)$/, 'C_{$1}'), d: (r.value - r.reference) / Math.hypot(r.total, r.reference_band) }))
const W = 900, L = 96, cw = (W - L) / 15, H = 92
const x = i => L + cw * (i + 0.5), y = v => 6 + H / 2 - (v / 3) * (H / 2)
</script>

<template>
  <div class="cs">
    <div class="lab"><span></span><span v-for="r in rows" :key="r.f"><LaTeX :formula="r.f" /></span></div>
    <svg :viewBox="`0 0 ${W} ${H + 12}`">
      <rect v-for="g in [0, 3, 6]" :key="g" :x="L + cw * g + 2" y="1" :width="cw * (g === 6 ? 9 : 3) - 4" :height="H + 10" class="bg" />
      <line v-for="t in [-2, -1, 1, 2]" :key="t" :x1="L" :x2="W" :y1="y(t)" :y2="y(t)" class="ds" />
      <line :x1="L" :x2="W" :y1="y(0)" :y2="y(0)" class="ref" />
      <text x="0" :y="y(0) - 2" class="rl">deviation</text><text x="0" :y="y(0) + 11" class="rs">dashed: 1σ, 2σ</text>
      <text v-for="t in [3, 2, 1, 0, -1, -2, -3]" :key="t" :x="L - 4" :y="y(t) + 3" class="tk">{{ t > 0 ? '+' + t : t < 0 ? '−' + -t : 0 }}</text>
      <g v-for="(r, i) in rows" :key="i"><line :x1="x(i)" :x2="x(i)" :y1="y(0)" :y2="y(r.d)" class="st" /><circle :cx="x(i)" :cy="y(r.d)" r="4" class="pt" /></g>
    </svg>
  </div>
</template>

<style scoped>
.lab { display:grid; grid-template-columns:10.667% repeat(15, minmax(0, 1fr)); font-size:13px; text-align:center; color:var(--model-fg); line-height:1.5; }
svg { display:block; width:100%; height:auto; }
.bg { fill:var(--model-panel); } .ds { stroke:var(--model-muted); stroke-width:.7; stroke-dasharray:3 3; opacity:.75; } .ref { stroke:var(--model-fg); stroke-width:1; }
.rl { font-size:12px; font-weight:700; fill:var(--ink); } .rs { font-size:10px; fill:var(--model-muted); } .tk { font-size:8.5px; fill:var(--model-muted); text-anchor:end; }
.st { stroke:var(--task-cls); stroke-width:1.6; } .pt { fill:var(--task-cls); }
</style>
