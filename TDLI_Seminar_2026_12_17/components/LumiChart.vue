<script setup>
// Integrated luminosity kept by the good-run list, per year and energy point (pb^-1). Source: PROJECT_GUIDE 2026-11-16 (P1 rule).
const years = [
  { y: '1992', v: [0, 22.88, 0] }, { y: '1993', v: [9.56, 15.18, 9.89] },
  { y: '1994', v: [0, 43.56, 0] }, { y: '1995', v: [8.42, 13.46, 9.14] },
]
const k = 5, base = 262
const bars = years.map((d, i) => {
  let top = base
  const seg = d.v.map((v, j) => { const h = v * k; top -= h; return { j, v, y: top, h } }).filter(s => s.v)
  return { ...d, x: 78 + i * 92, seg, top, tot: d.v.reduce((a, b) => a + b, 0) }
})
const cls = ['lo', 'pk', 'hi'], names = ['89.4 GeV', '91.2 GeV, the Z peak', '93.0 GeV']
</script>

<template>
  <svg viewBox="0 0 450 300" class="lc">
    <g v-for="t in [0, 10, 20, 30, 40]" :key="t"><path :d="`M58 ${base - t * k} H436`" class="gr" /><text x="52" :y="base - t * k + 3.5" text-anchor="end" class="tk">{{ t }}</text></g>
    <foreignObject x="-66" y="130" width="160" height="20" transform="rotate(-90 14 140)"><div class="fo">luminosity used, <LaTeX formula="{\rm pb}^{-1}" /></div></foreignObject>
    <g v-for="b in bars" :key="b.y">
      <g v-for="s in b.seg" :key="s.j"><rect :x="b.x" :y="s.y" width="60" :height="s.h - 1" rx="2" :class="cls[s.j]" /><text :x="b.x + 30" :y="s.y + s.h / 2 + 4" text-anchor="middle" class="in">{{ s.v.toFixed(1) }}</text></g>
      <text :x="b.x + 30" :y="b.top - 7" text-anchor="middle" class="tot">{{ b.tot.toFixed(1) }}</text>
      <text :x="b.x + 30" :y="base + 18" text-anchor="middle" class="yr">{{ b.y }}</text>
    </g>
    <g v-for="(n, j) in names" :key="n" :transform="`translate(74 ${14 + (2 - j) * 17})`"><rect width="11" height="11" rx="2" :class="cls[j]" /><text x="17" y="9.5" class="lg">{{ n }}</text></g>
  </svg>
</template>

<style scoped>
.lc { width:100%; height:auto; display:block; }
.gr { stroke:color-mix(in srgb, var(--model-muted) 22%, transparent); stroke-width:1; }
.fo { font:400 11.5px/18px var(--font); color:var(--model-muted); text-align:center; white-space:nowrap; }
.tk { font:400 10.5px var(--font); fill:var(--model-muted); } .ax { font:400 11.5px var(--font); fill:var(--model-muted); }
.lo { fill:var(--task-seg, #2e8b6f); } .pk { fill:var(--task-cls); } .hi { fill:var(--model-accent); }
.in { font:600 11px var(--font); fill:#fff; } .tot { font:700 14px var(--font); fill:var(--ink); }
.yr { font:600 13px var(--font); fill:var(--model-fg); } .lg { font:400 11.5px var(--font); fill:var(--model-fg); }
</style>
