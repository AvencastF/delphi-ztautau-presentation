<script setup>
// How the rho leg is reconstructed, by pi0 category, with the effective pair analysing power of the pi rho class. Source: Ztautau_20261208.pptx, "which pi0 reconstructions contribute to spin?".
defineProps({ step: { type: Number, default: 99 } })
const modes = [
  { n: 'Two photons', d: 'both photons resolved', k: 0.67, g: [[70, 15, 5], [82, 27, 5]] },
  { n: 'Merged', d: 'one shower, mass imposed', k: 0.66, g: [[76, 21, 8]] },
  { n: 'One photon', d: 'the second photon is lost', k: 0.59, g: [[76, 21, 5]] },
  { n: 'Cone proxy', d: 'neutral energy within 20°', k: 0.55, g: [[70, 14, 3], [80, 20, 3], [74, 28, 3]], cone: 1 },
  { n: 'No neutral', d: 'control region only', k: 0, g: [] },
]
</script>

<template>
  <div class="rm">
    <div class="r hd"><span></span><span>how the <LaTeX formula="\pi^0" /> is seen</span><span>analysing power of a <LaTeX formula="\pi\rho" /> pair</span></div>
    <div v-for="(m, i) in modes" :key="m.n" class="r" :class="{ off: step < (i < 2 ? 1 : i < 4 ? 2 : 3), ctl: !m.k }">
      <svg viewBox="0 0 100 40"><path d="M6 34 L62 12" class="trk" />
        <path v-if="m.cone" d="M6 34 L92 6 M6 34 L92 34" class="cone" />
        <circle v-for="(c, j) in m.g" :key="j" :cx="c[0]" :cy="c[1]" :r="c[2]" class="ph" /></svg>
      <span class="tx"><b>{{ m.n }}</b><small>{{ m.d }}</small></span>
      <span class="bar" v-if="m.k"><u :style="{ width: m.k * 100 + '%' }"></u><b>{{ m.k.toFixed(2) }}</b></span>
      <span class="bar none" v-else>not used for the spin</span>
    </div>
  </div>
</template>

<style scoped>
.r { display:grid; grid-template-columns:92px minmax(0, 1fr) 210px; column-gap:12px; align-items:center; height:52px; border-bottom:1px solid color-mix(in srgb, var(--model-muted) 22%, transparent); transition:opacity .45s; }
.r.hd { height:26px; font-size:11.5px; font-weight:700; color:var(--model-muted); border-bottom:1.5px solid var(--model-fg); white-space:nowrap; }
.off { opacity:.06; } svg { width:92px; height:auto; display:block; }
.trk { stroke:var(--ink); stroke-width:1.8; fill:none; } .lb { font:600 8px var(--font); fill:var(--model-muted); }
.ph { fill:var(--gold, #c79a2b); opacity:.9; } .cone { stroke:var(--model-muted); stroke-width:.8; stroke-dasharray:2.5 2; fill:none; }
.tx b { display:block; font-size:15.5px; line-height:1.2; color:var(--ink); white-space:nowrap; } .tx small { display:block; font-size:12px; color:var(--model-muted); white-space:nowrap; }
.bar { display:flex; align-items:center; gap:8px; } .bar u { display:block; height:16px; max-width:150px; flex:none; border-radius:2px; text-decoration:none; background:var(--task-seg); }
.bar b { font-size:16px; font-weight:700; color:var(--task-seg); } .bar.none { font-size:12.5px; font-style:italic; color:var(--model-muted); white-space:nowrap; }
</style>
