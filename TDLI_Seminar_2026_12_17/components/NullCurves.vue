<script setup>
// Share of the pseudo-experiments at the bound with a test statistic at or above a value, one panel
// per test, drawn from data/null.json (made by data/make_data.py from the saved plot numbers).
import numbers from '../data/null.json'
const names = { witness: ['Entanglement', 'witness'], bell: ['Fixed axes', '|Ckk − Crr|'], bell_mean: ['Fixed axes', 'mean'], chsh: ['Best axes', 'CHSH'] }
const W = 640, H = 366, L = 58, R = 38, T = 44, B = 72
const pow = { 0: '1', '-2': '10⁻²', '-4': '10⁻⁴', '-6': '10⁻⁶', '-8': '10⁻⁸', '-10': '10⁻¹⁰' }
const n = numbers.tests.length, pw = (W - L - R) / n, ph = H - T - B, floor = numbers.floor
const y = v => T + ph * Math.min(Math.max(v / floor, 0), 1)
const sigma = [[1, -0.7995], [2, -1.643], [3, -2.8697], [4, -4.4993], [5, -6.5426], [6, -9.0059]]
const toys = k => k >= 1e6 ? (k / 1e6) + ' million' : k.toLocaleString('en')
const panels = numbers.tests.map((t, i) => {
  const x0 = L + i * pw, x = v => x0 + 5 + (pw - 10) * v / t.reach
  const path = pts => pts.filter(p => p[1] >= floor).map((p, j) => (j ? 'L' : 'M') + x(p[0]).toFixed(1) + ' ' + y(p[1]).toFixed(1)).join('')
  const step = Math.ceil(t.reach / 4)
  const ticks = []; for (let v = step; v < t.reach * 0.97; v += step) ticks.push(v)
  const o = t.observed
  return { ...t, x0, x, path, ticks, label: names[t.test], count: toys(t.n_toys),
    sig: o.inside ? o.Z.toFixed(2) + 'σ' : Math.round(o.sqrt_q) + 'σ', how: o.inside ? '' : 'from the fit',
    ox: o.inside ? x(o.sqrt_q) : null, oy: o.inside ? y(o.log_p) : null, one: y(-Math.log10(t.n_toys)) }
})
</script>

<template>
  <svg class="null" :viewBox="`0 0 ${W} ${H}`" role="img" aria-label="Null distributions of the test statistics">
    <g v-for="e in [0, -2, -4, -6, -8, -10]" :key="e">
      <line class="grid" :x1="L" :x2="W - R" :y1="y(e)" :y2="y(e)" />
      <text class="tick" :x="L - 6" :y="y(e) + 3.5" text-anchor="end">{{ pow[e] }}</text>
    </g>
    <text v-for="s in sigma" :key="s[0]" class="tick sig" :x="W - R + 7" :y="y(s[1]) + 3.5">{{ s[0] }}σ</text>
    <text class="ax" :x="11" :y="T + ph / 2" :transform="`rotate(-90 11 ${T + ph / 2})`" text-anchor="middle">share of pseudo-experiments beyond</text>
    <g v-for="p in panels" :key="p.test">
      <rect class="frame" :x="p.x0" :y="T" :width="pw" :height="ph" />
      <text class="z" :x="p.x0 + pw / 2" :y="T - 20" text-anchor="middle">{{ p.sig }}</text>
      <text class="zs" :x="p.x0 + pw / 2" :y="T - 7" text-anchor="middle">{{ p.how || p.count + ' toys' }}</text>
      <line class="one" :x1="p.x0" :x2="p.x0 + pw" :y1="p.one" :y2="p.one" />
      <path class="gauss" :d="p.path(p.gauss)" />
      <path v-for="(s, k) in p.states" :key="k" class="state" :d="p.path(s)" />
      <path v-if="p.tail.length" class="tail" :d="p.path(p.tail)" />
      <path class="toys" :d="p.path(p.null)" />
      <g v-if="p.ox !== null">
        <line class="drop" :x1="p.ox" :x2="p.ox" :y1="p.oy" :y2="T + ph" />
        <line class="across" :x1="p.ox" :x2="W - R" :y1="p.oy" :y2="p.oy" />
        <circle class="obs" :cx="p.ox" :cy="p.oy" r="4.2" />
      </g>
      <g v-else>
        <line class="drop" :x1="p.x0 + pw - 30" :x2="p.x0 + pw - 7" :y1="T + ph - 16" :y2="T + ph - 16" />
        <path class="head" :d="`M${p.x0 + pw - 5} ${T + ph - 16}l-7 -3.5v7z`" />
        <text class="zs" :x="p.x0 + pw - 8" :y="T + ph - 24" text-anchor="end">data: off scale</text>
      </g>
      <text v-for="v in p.ticks" :key="v" class="tick" :x="p.x(v)" :y="T + ph + 13" text-anchor="middle">{{ v }}</text>
      <text class="name" :x="p.x0 + pw / 2" :y="T + ph + 31" text-anchor="middle">{{ p.label[0] }}</text>
      <text class="name b" :x="p.x0 + pw / 2" :y="T + ph + 45" text-anchor="middle">{{ p.label[1] }}</text>
    </g>
    <text class="ax" :x="L + (W - L - R) / 2" :y="H - 4" text-anchor="middle">distance from the bound, √q</text>
  </svg>
</template>

<style scoped>
.null { width:100%; height:auto; display:block; font-family:inherit; }
.frame { fill:none; stroke:var(--model-muted); stroke-width:.8; opacity:.55; }
.grid { stroke:var(--model-muted); stroke-width:.5; opacity:.16; }
.tick { font-size:10.5px; fill:var(--model-muted); font-variant-numeric:tabular-nums; }
.tick.sig { fill:var(--model-fg); }
.ax { font-size:10.5px; fill:var(--model-muted); }
.z { font-size:17px; font-weight:700; fill:var(--task-cls); letter-spacing:-.02em; }
.zs { font-size:9.5px; fill:var(--model-muted); }
.name { font-size:11px; fill:var(--model-muted); }
.name.b { font-size:12px; font-weight:600; fill:var(--model-fg); }
.gauss { fill:none; stroke:var(--model-muted); stroke-width:1; opacity:.75; }
.state { fill:none; stroke:var(--model-accent); stroke-width:1; opacity:.3; }
.toys { fill:none; stroke:var(--model-accent); stroke-width:2.1; stroke-linejoin:round; }
.tail { fill:none; stroke:var(--model-accent); stroke-width:1.2; stroke-dasharray:4 3; }
.one { stroke:var(--model-muted); stroke-width:.7; stroke-dasharray:1.5 3; opacity:.7; }
.drop { stroke:var(--task-cls); stroke-width:1.6; }
.across { stroke:var(--task-cls); stroke-width:.8; stroke-dasharray:2 3; opacity:.6; }
.obs { fill:var(--task-cls); stroke:var(--model-bg, #fff); stroke-width:1.4; }
.head { fill:var(--task-cls); }
</style>
