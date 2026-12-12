<script setup>
// Simulated samples: process, generator, generated events, simulation / data. Source: Ztautau_20261208.pptx, "MC samples summary".
defineProps({ step: { type: Number, default: 99 } })
const groups = [
  { name: 'Signal', cls: 'sg', at: 0, rows: [
    [['\\tau', ' pairs'], 'KKMC + TAUOLA', '16.1 M', 94],
    [['\\tau', ' pairs, ', '\\pi\\pi', ' only'], 'KKMC + TAUOLA', '2.0 M', 956] ] },
  { name: 'Backgrounds', cls: 'bg', at: 1, rows: [
    [['\\mu', ' pairs'], 'KKMC', '5.2 M', 30],
    [['', 'Bhabha'], 'BHWIDE', '12.4 M', 4.7],
    [['Z\\to', ' hadrons'], 'Pythia 8', '7.1 M', 2],
    [['', 'two-photon'], 'Pythia 8', '3.4 M', 4] ] },
  { name: 'Alternative signal', cls: 'al', at: 2, rows: [
    [['\\tau', ' pairs, SM spin'], 'Pythia 8', '', 0],
    [['\\tau', ' pairs, spin off'], 'Pythia 8', '', 0] ] },
]
const w = r => 6 + 92 * Math.log10(r) / 3
</script>

<template>
  <div class="st">
    <div class="hd"><span></span><span>generator</span><span class="n">generated</span><span>simulation / data</span></div>
    <div v-for="g in groups" :key="g.name" class="grp" :class="[g.cls, { off: step < g.at }]">
      <h5>{{ g.name }}</h5>
      <div v-for="r in g.rows" :key="r[0].join()" class="row">
        <span class="p"><template v-for="(t, k) in r[0]" :key="k"><LaTeX v-if="k % 2 === 0 && t" :formula="t" /><template v-else>{{ t }}</template></template></span><span class="gen"><i>{{ r[1] }}</i></span><span class="n">{{ r[2] }}</span>
        <span class="bar"><template v-if="r[3]"><u :style="{ width: w(r[3]) + 'px' }"></u><b>×{{ r[3] }}</b></template><em v-else>for the bias test</em></span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.st { font-size:14.5px; color:var(--model-fg); }
.hd, .row { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1fr) 58px 140px; column-gap:10px; align-items:center; white-space:nowrap; }
.hd { padding:0 12px 4px; font-size:11.5px; color:var(--model-muted); }
.grp { margin-bottom:7px; padding:6px 12px 6px; border-radius:8px; background:var(--model-panel); border-left:3px solid var(--model-accent); transition:opacity .45s; }
.grp.off { opacity:.08; } .grp.bg { border-left-color:var(--task-cls); } .grp.al { border-left-color:var(--task-seg, #2e8b6f); }
h5 { margin:0 0 3px; font-size:12px; font-weight:700; letter-spacing:.04em; text-transform:uppercase; color:var(--model-accent); }
.bg h5 { color:var(--task-cls); } .al h5 { color:var(--task-seg, #2e8b6f); }
.row { line-height:1.62; } .p { font-weight:600; }
.gen i { font-style:normal; font-size:12px; padding:2px 7px; border-radius:4px; background:color-mix(in srgb, var(--ink) 8%, transparent); }
.n { text-align:right; font-variant-numeric:tabular-nums; }
.bar { display:flex; align-items:center; gap:7px; } .bar u { display:block; height:11px; border-radius:2px; background:var(--model-accent); text-decoration:none; }
.bg .bar u { background:var(--task-cls); } .bar b { font-size:13px; } .bar em { font-size:12.5px; color:var(--model-muted); }
</style>
