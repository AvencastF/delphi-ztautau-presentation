<script setup>
// Pull means and widths of the 15 spin coefficients, 2000 pseudo-experiments at the observed fit.
// Source: final_results/pruned_28_sources_bell_20261210/plots-observed-calibsyst/validation_2_pulls.json
const rows = [
  ['B^+_n', 0.002, 0.022, 0.996, 0.017], ['B^+_r', -0.015, 0.023, 1.029, 0.016], ['B^+_k', 0.175, 0.025, 0.991, 0.018],
  ['B^-_n', -0.016, 0.022, 0.994, 0.015], ['B^-_r', 0.009, 0.024, 1.012, 0.014], ['B^-_k', 0.151, 0.022, 1.007, 0.017],
  ['C_{nn}', 0.003, 0.023, 1.005, 0.015], ['C_{nr}', 0.007, 0.022, 1.004, 0.016], ['C_{nk}', -0.003, 0.023, 0.985, 0.014],
  ['C_{rn}', -0.016, 0.019, 0.999, 0.016], ['C_{rr}', -0.034, 0.023, 1.005, 0.014], ['C_{rk}', 0.021, 0.024, 1.001, 0.017],
  ['C_{kn}', 0.009, 0.021, 1.002, 0.016], ['C_{kr}', 0.013, 0.023, 0.992, 0.016], ['C_{kk}', 0.010, 0.024, 1.024, 0.016],
]
const W = 900, L = 96, cw = (W - L) / 15, RH = 40
const x = i => L + cw * (i + 0.5)
const ym = v => 4 + RH / 2 - (v / 0.3) * (RH / 2)
const yw = v => 4 + RH + 8 + RH / 2 - ((v - 1) / 0.1) * (RH / 2)
const hot = r => Math.abs(r[1]) > 0.1
</script>

<template>
  <div class="ps">
    <div class="lab"><span></span><span v-for="r in rows" :key="r[0]" :class="{ hot: hot(r) }"><LaTeX :formula="r[0]" /></span></div>
    <svg :viewBox="`0 0 ${W} ${2 * RH + 16}`">
      <rect v-for="g in [0, 3, 6]" :key="g" :x="L + cw * g + 2" y="2" :width="cw * (g === 6 ? 9 : 3) - 4" :height="2 * RH + 12" class="bg" />
      <g v-for="(o, k) in [ym(0), yw(1)]" :key="k">
        <line :x1="L" :x2="W" :y1="o" :y2="o" class="ref" />
        <line :x1="L" :x2="W" :y1="o - RH / 2" :y2="o - RH / 2" class="lim" /><line :x1="L" :x2="W" :y1="o + RH / 2" :y2="o + RH / 2" class="lim" />
      </g>
      <text x="0" :y="ym(0) - 2" class="rl">pull mean</text><text x="0" :y="ym(0) + 11" class="rs">expected 0</text>
      <text x="0" :y="yw(1) - 2" class="rl">pull width</text><text x="0" :y="yw(1) + 11" class="rs">expected 1</text>
      <text :x="L - 4" :y="ym(0.3) + 7" class="tk">+0.3</text><text :x="L - 4" :y="ym(-0.3) + 1" class="tk">−0.3</text>
      <text :x="L - 4" :y="yw(1.1) + 7" class="tk">1.1</text><text :x="L - 4" :y="yw(0.9) + 1" class="tk">0.9</text>
      <g v-for="(r, i) in rows" :key="i">
        <g :class="{ hot: hot(r) }"><line :x1="x(i)" :x2="x(i)" :y1="ym(r[1] - r[2])" :y2="ym(r[1] + r[2])" class="eb" /><circle :cx="x(i)" :cy="ym(r[1])" r="3.6" class="pt" /></g>
        <line :x1="x(i)" :x2="x(i)" :y1="yw(r[3] - r[4])" :y2="yw(r[3] + r[4])" class="eb" /><circle :cx="x(i)" :cy="yw(r[3])" r="3.6" class="pt" />
      </g>
    </svg>
  </div>
</template>

<style scoped>
.lab { display:grid; grid-template-columns:10.667% repeat(15, minmax(0, 1fr)); font-size:13px; text-align:center; color:var(--model-fg); line-height:1.5; }
.lab .hot { color:var(--model-accent); }
svg { display:block; width:100%; height:auto; }
.bg { fill:var(--model-panel); } .ref { stroke:var(--model-fg); stroke-width:1; } .lim { stroke:var(--model-muted); stroke-width:.6; stroke-dasharray:2 3; opacity:.6; }
.rl { font-size:12px; font-weight:700; fill:var(--ink); } .rs { font-size:10px; fill:var(--model-muted); } .tk { font-size:8.5px; fill:var(--model-muted); text-anchor:end; }
.eb { stroke:var(--task-cls); stroke-width:1.6; } .pt { fill:var(--task-cls); } .hot .eb { stroke:var(--model-accent); } .hot .pt { fill:var(--model-accent); }
</style>
