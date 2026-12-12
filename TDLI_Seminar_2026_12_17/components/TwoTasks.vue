<script setup>
// How EveNet is used in this analysis: two fine-tuned tasks, their inputs and outputs. Source: Ztautau_20261208.pptx, "Input optimization for EveNet".
defineProps({ step: { type: Number, default: 99 } })
const kinds = ['e', 'μ', 'π', 'ρ']
const draws = Array.from({ length: 16 }, (_, i) => { const a = i * 2.4, r = 6 + (i * 7 % 11) * 1.9; return [78 + r * Math.cos(a) * 1.25, 30 + r * Math.sin(a) * 0.8] })
</script>

<template>
  <div class="tt">
    <div class="hd"><span>Inputs</span><span></span><span>Model</span><span></span><span>Output</span></div>

    <div class="lane cl" :class="{ off: step < 1 }">
      <div class="in">
        <p><i>each particle</i><u>E, p<sub>T</sub>, η, φ, charge</u><u class="x">electron, muon tags</u><u class="x">calorimeter showers</u><u class="x">impact parameter</u></p>
        <p><i>the event</i><u>16 event variables</u><u>far photons</u></p>
      </div>
      <div class="ar">→</div>
      <div class="md"><b>1 · Decay classification</b><span>EveNet, classification head</span></div>
      <div class="ar">→</div>
      <div class="out">
        <svg viewBox="0 0 92 78" class="grid"><text x="2" y="8" class="ax b">τ⁻ decay</text><text x="76" y="76" class="ax b">τ⁺</text>
          <g v-for="(a, i) in kinds" :key="a"><text x="6" :y="24 + i * 14" class="k">{{ a }}</text><text :x="23 + i * 14" y="76" text-anchor="middle" class="k">{{ a }}</text>
            <rect v-for="(b, j) in kinds" :key="b" :x="17 + j * 14" :y="13 + i * 14" width="12" height="12" rx="2" :class="{ hot: i === 2 && j === 3 }" /></g></svg>
        <div><b>16 charge-ordered classes</b><span>(τ⁻ decay, τ⁺ decay): π⁻ρ⁺ ≠ ρ⁻π⁺</span><span>score below 0.5: control sample</span></div>
      </div>
    </div>

    <div class="link" :class="{ off: step < 2 }"><span>the charge-ordered class is an input to the second model</span></div>

    <div class="lane nu" :class="{ off: step < 2 }">
      <div class="in">
        <p><i>each particle</i><u>E, p<sub>T</sub>, η, φ, charge</u><em>no identification inputs</em></p>
        <p><i>the event</i><u>16 event variables</u><u>far photons</u><u class="x">impact parameters</u><u class="c">decay class</u></p>
      </div>
      <div class="ar">→</div>
      <div class="md"><b>2 · Neutrino reconstruction</b><span>EveNet, diffusion head</span></div>
      <div class="ar">→</div>
      <div class="out">
        <svg viewBox="0 0 120 62" class="cone"><path d="M4 56 L112 30" class="trk" /><text x="30" y="60" class="ax">leading track</text>
          <circle v-for="(d, i) in draws" :key="i" :cx="d[0]" :cy="d[1]" r="2.1" class="dr" /><path d="M4 56 L78 30" class="tau" /></svg>
        <div><b>The τ direction</b><span>(Δθ, Δφ) from the leading track</span><span>16 draws per event</span></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.tt { font-size:13px; color:var(--model-fg); }
.hd, .lane { display:grid; grid-template-columns:minmax(0, 1.2fr) 20px 204px 20px minmax(0, 1.2fr); align-items:center; column-gap:6px; }
.hd { padding:0 14px 4px; font-size:11.5px; font-weight:700; letter-spacing:.07em; text-transform:uppercase; color:var(--model-muted); }
.lane { padding:12px 14px; border-radius:9px; background:var(--model-panel); border-left:4px solid var(--task-cls); transition:opacity .45s; --c:var(--task-cls); }
.lane.nu { border-left-color:var(--task-seg); --c:var(--task-seg); } .off { opacity:.08; }
.in p { margin:0; display:flex; flex-wrap:wrap; align-items:center; gap:5px 6px; } .in p + p { margin-top:8px; }
.in i { width:76px; font-style:normal; font-size:11.5px; font-weight:700; color:var(--model-muted); }
.in u { text-decoration:none; padding:2px 7px; border-radius:5px; font-size:12px; white-space:nowrap; background:color-mix(in srgb, var(--ink) 9%, transparent); }
.in u.x { background:color-mix(in srgb, var(--c) 20%, transparent); font-weight:600; } .in u.c { background:var(--task-cls); color:#fff; font-weight:600; }
.in em { font-size:12px; color:var(--model-muted); white-space:nowrap; }
.ar { font-size:22px; color:var(--model-muted); text-align:center; }
.md { padding:12px 10px; border-radius:8px; background:var(--c); color:#fff; text-align:center; }
.md b { display:block; font-size:14.5px; line-height:1.25; white-space:nowrap; } .md span { display:block; margin-top:3px; font-size:11.5px; opacity:.9; white-space:nowrap; }
.out { display:flex; align-items:center; gap:10px; } .out svg { flex:none; } .grid { width:92px; } .cone { width:100px; }
.out b { display:block; font-size:15px; color:var(--c); white-space:nowrap; } .out span { display:block; font-size:11.8px; line-height:1.45; white-space:nowrap; }
.grid rect { fill:color-mix(in srgb, var(--task-cls) 22%, transparent); } .grid rect.hot { fill:var(--task-cls); }
.ax { font:400 7.5px var(--font); fill:var(--model-muted); } .ax.b { font-weight:700; fill:var(--task-cls); } .ax.t { fill:var(--task-seg); font-weight:600; } .k { font:600 8.5px var(--font); fill:var(--model-fg); }
.trk { stroke:var(--ink); stroke-width:1.6; fill:none; } .tau { stroke:var(--task-seg); stroke-width:1.2; stroke-dasharray:3 2; fill:none; } .dr { fill:var(--task-seg); opacity:.75; }
.link { height:26px; display:flex; align-items:center; justify-content:flex-end; padding-right:190px; font-size:12px; font-style:italic; color:var(--task-cls); transition:opacity .45s; }
.link span::before { content:'↓ '; font-style:normal; font-weight:700; }
</style>
