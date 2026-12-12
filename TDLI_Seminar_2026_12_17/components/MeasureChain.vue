<script setup>
// Overview of the measurement: select, classify, reconstruct the neutrinos, fit. One drawing and one number per step.
defineProps({ step: { type: Number, default: 99 } })
const dots = Array.from({ length: 16 }, (_, i) => { const a = i * 2.4, r = 5 + (i * 7 % 11) * 1.7; return [78 + r * Math.cos(a) * 1.2, 26 + r * Math.sin(a) * 0.8] })
const hist = [10, 16, 25, 33, 38, 36, 29, 21, 14, 9]
</script>

<template>
  <div class="mc">
    <div class="st a">
      <h4><i>1</i>Select</h4>
      <svg viewBox="0 0 120 64"><path d="M8 6 H112 L74 36 V58 H46 V36 Z" class="fun" /><circle v-for="k in 9" :key="k" :cx="18 + k * 9" :cy="13 + (k * 5 % 7)" r="2" class="d0" /><circle v-for="k in 3" :key="'s' + k" cx="60" :cy="38 + k * 5" r="2.2" class="d1" /></svg>
      <b>37,894</b><span>events in the fit</span>
      <p>from 52,243 after the preselection</p>
      <u class="by none"><LaTeX formula="\tau" /> at large angle: <LaTeX formula="|\cos\Theta|<0.59" /></u>
    </div>
    <div class="st b" :class="{ off: step < 1 }">
      <h4><i>2</i>Classify</h4>
      <svg viewBox="0 0 120 64"><g transform="translate(34 4)"><template v-for="i in 4"><rect v-for="j in 4" :key="i + '-' + j" :x="(j - 1) * 14" :y="(i - 1) * 14" width="12" height="12" rx="2" :class="{ hot: i === 3 && j === 4 }" class="cl" /></template></g></svg>
      <b>16</b><span>decay classes</span>
      <p>29,774 events; 8,120 as controls</p>
      <u class="by">EveNet, classification</u>
    </div>
    <div class="st c" :class="{ off: step < 2 }">
      <h4><i>3</i>Neutrinos</h4>
      <svg viewBox="0 0 120 64"><path d="M8 56 L112 28" class="trk" /><circle v-for="(d, i) in dots" :key="i" :cx="d[0]" :cy="d[1]" r="2.1" class="dr" /><path d="M8 56 L78 26" class="tau" /></svg>
      <b>16</b><span>draws per event</span>
      <p>weight 1/16 each: one event</p>
      <u class="by">EveNet, diffusion</u>
    </div>
    <div class="st d" :class="{ off: step < 3 }">
      <h4><i>4</i>Fit</h4>
      <svg viewBox="0 0 120 64"><rect v-for="(h, i) in hist" :key="i" :x="12 + i * 9.6" :y="58 - h" width="8.6" :height="h" class="hb" /><circle v-for="(h, i) in hist" :key="'p' + i" :cx="16.3 + i * 9.6" :cy="58 - h + (i % 3 - 1) * 2.2" r="2" class="pt" /></svg>
      <b>15</b><span>spin coefficients</span>
      <p>simulation fitted to the data</p>
      <u class="by none">least squares</u>
    </div>
  </div>
</template>

<style scoped>
.mc { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:18px; }
.st { position:relative; padding:18px 14px 20px; border-radius:9px; background:var(--model-panel); border-top:3px solid var(--ink); text-align:center; transition:opacity .45s; --c:var(--ink); }
.st.b { --c:var(--task-cls); } .st.c { --c:var(--task-seg); } .st.d { --c:var(--model-accent); } .st { border-top-color:var(--c); }
.st.off { opacity:.08; }
.st:not(:last-child)::after { content:''; position:absolute; right:-14px; top:50%; border:7px solid transparent; border-left-color:var(--model-muted); transform:translateY(-50%); }
h4 { margin:0 0 10px; font-size:19px; font-weight:700; color:var(--ink); white-space:nowrap; text-align:left; }
h4 i { margin-right:8px; font-style:normal; font-size:12px; color:var(--model-muted); }
svg { width:168px; height:auto; display:block; margin:4px auto 14px; }
.st > b { display:block; font-size:40px; line-height:1; font-weight:700; letter-spacing:-.03em; color:var(--c); }
.st > span { display:block; margin:5px 0 10px; font-size:15px; font-weight:600; color:var(--model-fg); white-space:nowrap; }
p { margin:0; font-size:13px; line-height:1.5; color:var(--model-muted); white-space:nowrap; }
.by { display:inline-block; margin-top:14px; padding:3px 11px; border-radius:6px; text-decoration:none; font-size:12.5px; font-weight:700; color:#fff !important; background:var(--c); white-space:nowrap; }
.by.none { color:var(--model-muted) !important; background:color-mix(in srgb, var(--ink) 8%, transparent); font-weight:500; }
.fun { fill:color-mix(in srgb, var(--ink) 8%, transparent); stroke:var(--ink); stroke-width:1.2; } .d0 { fill:var(--model-muted); opacity:.6; } .d1 { fill:var(--model-accent); }
.cl { fill:color-mix(in srgb, var(--task-cls) 22%, transparent); } .cl.hot { fill:var(--task-cls); }
.trk { stroke:var(--ink); stroke-width:1.6; fill:none; } .tau { stroke:var(--task-seg); stroke-width:1.2; stroke-dasharray:3 2; fill:none; } .dr { fill:var(--task-seg); opacity:.75; }
.hb { fill:color-mix(in srgb, var(--model-accent) 28%, transparent); } .pt { fill:var(--ink); }
</style>
