<script setup>
// D(Theta) = sin^2 / (1 + cos^2): how the transverse spin correlation depends on the scattering angle.
const W = 300, H = 150, L = 34, B = 30, T = 12, R = 10
const x = c => L + (W - L - R) * (c + 1) / 2, y = d => T + (H - T - B) * (1 - d)
let d = ''
for (let i = 0; i <= 80; i++) { const c = -1 + i / 40, v = (1 - c * c) / (1 + c * c); d += (i ? 'L' : 'M') + x(c).toFixed(1) + ' ' + y(v).toFixed(1) }
</script>

<template>
  <svg class="af" :viewBox="`0 0 ${W} ${H}`" role="img" aria-label="The factor D as a function of the cosine of the scattering angle">
    <line :x1="L" :x2="W - R" :y1="y(0)" :y2="y(0)" class="ax" /><line :x1="L" :x2="L" :y1="y(0)" :y2="T" class="ax" />
    <line :x1="L" :x2="W - R" :y1="y(1)" :y2="y(1)" class="g" />
    <path :d="d" class="c" />
    <circle :cx="x(0)" :cy="y(1)" r="3.6" class="pt" />
    <text :x="x(0)" :y="y(0.42)" text-anchor="middle" class="lab">maximal at 90° to the beam</text>
    <text :x="L - 5" :y="y(1) + 4" text-anchor="end" class="t">1</text><text :x="L - 5" :y="y(0) + 4" text-anchor="end" class="t">0</text>
    <text v-for="c in [-1, 0, 1]" :key="c" :x="x(c)" :y="H - 15" text-anchor="middle" class="t">{{ c }}</text>
    <text :x="W - R" :y="H - 2" text-anchor="end" class="t">cos Θ, scattering angle</text>
    <text :x="L + 6" :y="T + 22" class="t">D(Θ)</text>
  </svg>
</template>

<style scoped>
.af { width:100%; max-width:330px; height:auto; display:block; }
.ax { stroke:var(--model-muted); stroke-width:1; } .g { stroke:var(--model-muted); stroke-width:.6; stroke-dasharray:2 4; opacity:.6; }
.c { fill:none; stroke:var(--task-cls); stroke-width:2.4; } .pt { fill:var(--task-cls); }
.t { font-size:10.5px; fill:var(--model-muted); } .lab { font-size:10.5px; fill:var(--task-cls); font-weight:600; }
</style>
