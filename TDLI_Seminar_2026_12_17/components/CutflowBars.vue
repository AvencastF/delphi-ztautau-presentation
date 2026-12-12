<script setup>
// Preselection cutflow: data events and simulated composition after selected steps. Source: Ztautau_20261208.pptx, "Cutflow: Preselection".
defineProps({ step: { type: Number, default: 99 } })
const raw = [
  ['Two hemispheres', 885974, [142165, 149514, 331481, 434261]],
  ['Track quality, isolation', 312276, [77798, 103047, 116352, 3043]],
  ['Acollinearity', 109759, [66264, 16049, 24781, 554]],
  ['Bhabha veto', 87561, [65377, 15665, 4681, 554]],
  ['One charged particle per side', 69310, [50975, 15274, 2678, 356]],
  ['Muon-pair veto', 52243, [50157, 893, 781, 353]],
]
const W = 250
const rows = raw.map(([name, n, c]) => {
  const tot = c.reduce((a, b) => a + b, 0); let x = 0
  return { name, n: n.toLocaleString('en-US'), tau: Math.round(100 * c[0] / tot), seg: c.map((v, j) => { const w = W * v / tot; const s = { j, x, w }; x += w; return s }) }
})
const cls = ['ta', 'mu', 'ee', 'ot'], names = [['\\tau', ' pairs'], ['\\mu', ' pairs'], ['', 'Bhabha'], ['', 'other']]
</script>

<template>
  <svg viewBox="0 0 520 330" class="cf">
    <g v-for="(n, j) in names" :key="j" :transform="`translate(${200 + j * 62} 4)`"><rect width="11" height="11" rx="2" :class="cls[j]" /><foreignObject x="16" y="-4" width="48" height="20"><div class="fo"><LaTeX v-if="n[0]" :formula="n[0]" />{{ n[1] }}</div></foreignObject></g>
    <text x="190" y="13" text-anchor="end" class="hd">data events</text><foreignObject x="440" y="0" width="70" height="20"><div class="fo r"><LaTeX formula="\tau" /> share</div></foreignObject>
    <g v-for="(r, i) in rows" :key="r.name" :transform="`translate(0 ${32 + i * 49})`" :class="{ last: i === 5, off: i === 5 && step < 1 }">
      <text x="0" y="14" class="nm">{{ r.name }}</text><text x="190" y="33" text-anchor="end" class="ct">{{ r.n }}</text>
      <rect v-for="s in r.seg" :key="s.j" :x="200 + s.x" y="16" :width="Math.max(s.w - 0.8, 0.4)" height="22" :class="cls[s.j]" />
      <text x="510" y="33" text-anchor="end" class="pc">{{ r.tau }}%</text>
    </g>
  </svg>
</template>

<style scoped>
.cf { width:100%; height:auto; display:block; }
.ta { fill:var(--model-accent); } .mu { fill:var(--task-cls); } .ee { fill:var(--gold, #c79a2b); } .ot { fill:color-mix(in srgb, var(--model-muted) 45%, transparent); }
.lg, .hd { font:400 11px var(--font); fill:var(--model-muted); } .lg { fill:var(--model-fg); }
.fo { font:400 11px/18px var(--font); color:var(--model-fg); white-space:nowrap; } .fo.r { text-align:right; color:var(--model-muted); }
.nm { font:600 12.5px var(--font); fill:var(--model-fg); } .ct { font:400 13px var(--font); fill:var(--model-fg); font-variant-numeric:tabular-nums; }
.pc { font:700 15px var(--font); fill:var(--model-accent); }
.last .nm, .last .ct { font-weight:700; fill:var(--ink); } .last .pc { font-size:19px; }
g { transition:opacity .45s; } g.off { opacity:.08; }
</style>
