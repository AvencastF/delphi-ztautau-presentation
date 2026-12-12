<script setup>
// The nine products of decay-angle cosines in data, with the fit: the distribution and, below it,
// the right-minus-left asymmetry in bins of the absolute value.  Numbers: data/observables.json.
import numbers from '../data/observables.json'
const W = 660, H = 446, L = 34, T = 6, gx = 12, gy = 30
const cw = (W - L - 2 * gx) / 3, ch = (H - T - 2 * gy - 36) / 3, top = ch * 0.6, low = ch * 0.34
const lo = -8, hi = 24                                           // asymmetry range, per cent
const panels = numbers.panels.map((p, k) => {
  const x0 = L + (k % 3) * (cw + gx), y0 = T + Math.floor(k / 3) * (ch + gy), nb = p.data.length
  const bw = cw / nb, max = Math.max(...p.data) * 1.12
  const y = v => y0 + top * (1 - v / max)
  const a = v => y0 + ch - low * (Math.min(Math.max(100 * v, lo), hi) - lo) / (hi - lo)
  const half = nb / 2, hw = cw / half
  return { ...p, x0, y0, diag: p.axes[0] === p.axes[1],
    fit: p.fit.map((v, i) => (i ? 'L' : 'M') + (x0 + i * bw).toFixed(1) + ' ' + y(v).toFixed(1) + 'H' + (x0 + (i + 1) * bw).toFixed(1)).join(''),
    pts: p.data.map((v, i) => ({ x: x0 + (i + 0.5) * bw, y: y(v), e: top * p.error[i] / max })),
    afit: p.asymmetry_fit.map((v, i) => (i ? 'L' : 'M') + (x0 + i * hw).toFixed(1) + ' ' + a(v).toFixed(1) + 'H' + (x0 + (i + 1) * hw).toFixed(1)).join(''),
    apts: p.asymmetry.map((v, i) => ({ x: x0 + (i + 0.5) * hw, y: a(v), y1: a(v - p.asymmetry_error[i]), y2: a(v + p.asymmetry_error[i]) })),
    zero: a(0), a }
})
</script>

<template>
  <svg class="obs" :viewBox="`0 0 ${W} ${H}`" role="img" aria-label="Data and fit for the nine correlation observables">
    <g v-for="p in panels" :key="p.axes" :class="{ diag: p.diag }">
      <rect class="frame" :x="p.x0" :y="p.y0" :width="cw" :height="top" />
      <rect class="frame" :x="p.x0" :y="p.y0 + ch - low" :width="cw" :height="low" />
      <line class="mid" :x1="p.x0 + cw / 2" :x2="p.x0 + cw / 2" :y1="p.y0" :y2="p.y0 + top" />
      <path class="fit" :d="p.fit" />
      <g v-for="(q, i) in p.pts" :key="i"><line class="err" :x1="q.x" :x2="q.x" :y1="q.y - q.e" :y2="q.y + q.e" /><circle class="pt" :cx="q.x" :cy="q.y" r="2.3" /></g>
      <text class="lab" :x="p.x0 + 7" :y="p.y0 + 16">C</text><text class="lab sub" :x="p.x0 + 16" :y="p.y0 + 19">{{ p.axes }}</text>
      <line class="zero" :x1="p.x0" :x2="p.x0 + cw" :y1="p.zero" :y2="p.zero" />
      <path class="fit" :d="p.afit" />
      <g v-for="(q, i) in p.apts" :key="'a' + i"><line class="err" :x1="q.x" :x2="q.x" :y1="q.y1" :y2="q.y2" /><circle class="pt" :cx="q.x" :cy="q.y" r="2.3" /></g>
      <text v-if="p.x0 < L + 1" class="tick" :x="p.x0 - 4" :y="p.a(0.2) + 3" text-anchor="end">20%</text>
      <text v-if="p.x0 < L + 1" class="tick" :x="p.x0 - 4" :y="p.zero + 3" text-anchor="end">0</text>
      <text class="tick" :x="p.x0" :y="p.y0 + top + 10">−1</text>
      <text class="tick" :x="p.x0 + cw" :y="p.y0 + top + 10" text-anchor="end">+1</text>
      <text class="tick" :x="p.x0" :y="p.y0 + ch + 10">0</text>
      <text class="tick" :x="p.x0 + cw" :y="p.y0 + ch + 10" text-anchor="end">1</text>
    </g>
    <text class="cap" :x="L" :y="H - 4">upper: events against the product · lower: right − left asymmetry against its absolute value · points: data, line: fit</text>
  </svg>
</template>

<style scoped>
.obs { width:100%; height:auto; display:block; font-family:inherit; }
.frame { fill:none; stroke:var(--model-muted); stroke-width:.7; opacity:.5; }
.diag .frame { stroke:var(--model-accent); stroke-width:1.2; opacity:.9; }
.mid, .zero { stroke:var(--model-muted); stroke-width:.6; stroke-dasharray:2 3; opacity:.7; }
.fit { fill:none; stroke:var(--task-cls); stroke-width:1.5; }
.pt { fill:var(--model-fg); }
.err { stroke:var(--model-fg); stroke-width:.9; }
.lab { font-size:13px; font-style:italic; fill:var(--model-muted); }
.lab.sub { font-size:9.5px; }
.diag .lab { fill:var(--model-accent); font-weight:600; }
.tick { font-size:8.8px; fill:var(--model-muted); }
.cap { font-size:11px; fill:var(--model-muted); }
</style>
