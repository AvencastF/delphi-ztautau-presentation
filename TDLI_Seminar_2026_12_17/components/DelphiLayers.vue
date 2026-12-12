<script setup>
// The DELPHI barrel from the beam outwards, and how far each kind of particle gets. Schematic, not to scale.
defineProps({ step: { type: Number, default: 99 } })
const layers = [
  { x: 40, w: 28, name: 'Si', sub: 'vertex', cls: 'b-trk' },
  { x: 72, w: 98, name: 'TPC', sub: 'tracks, momentum, dE/dx', cls: 'b-trk' },
  { x: 174, w: 42, name: 'RICH', sub: 'Cherenkov', cls: 'b-pid' },
  { x: 220, w: 64, name: 'HPC', sub: 'photons, electrons', cls: 'b-em' },
  { x: 288, w: 20, name: 'coil', sub: '1.2 T', cls: 'b-coil' },
  { x: 312, w: 72, name: 'HCAL', sub: 'hadrons', cls: 'b-had' },
  { x: 388, w: 30, name: 'muon', sub: 'muons', cls: 'b-mu' },
]
const parts = [
  { y: 64, name: 'e', end: 256, cls: 'e', blob: 'em', dash: false },
  { y: 98, name: 'γ', end: 256, cls: 'g', blob: 'em', dash: true },
  { y: 132, name: 'π±', end: 356, cls: 'pi', blob: 'had', dash: false },
  { y: 166, name: 'μ', end: 424, cls: 'm', blob: '', dash: false },
  { y: 200, name: 'ν', end: 430, cls: 'nu', blob: '', dash: true },
]
</script>

<template>
  <svg class="dl" viewBox="0 0 440 256" role="img" aria-label="Layers of the DELPHI detector and the particles each one stops">
    <text x="40" y="12" class="cap">from the beam outwards →</text>
    <g v-for="(l, i) in layers" :key="l.name">
      <rect :x="l.x" y="34" :width="l.w" height="186" :class="['band', l.cls]" rx="2" />
      <text :x="l.x + l.w / 2" y="28" text-anchor="middle" class="ln">{{ l.name }}</text>
      <text :x="l.x + l.w / 2" :y="i % 2 ? 246 : 233" text-anchor="middle" class="ls">{{ l.sub }}</text>
    </g>
    <g v-for="p in parts" :key="p.name" :class="['pt', p.cls]">
      <text x="26" :y="p.y + 5" text-anchor="end" class="pn">{{ p.name }}</text>
      <line v-if="p.cls === 'g'" x1="34" :x2="234" :y1="p.y" :y2="p.y" class="inv" />
      <line v-else-if="p.cls === 'nu'" x1="34" :x2="p.end" :y1="p.y" :y2="p.y" class="inv" />
      <line v-else x1="34" :x2="p.end" :y1="p.y" :y2="p.y" class="trk" />
      <path v-if="p.blob" :d="`M${p.end - 22} ${p.y} l22 -9 l8 9 l-8 9 z`" class="blob" />
      <text v-if="p.cls === 'nu'" x="430" :y="p.y - 6" text-anchor="end" class="ls">not detected</text>
    </g>
  </svg>
</template>

<style scoped>
.dl { width:100%; height:auto; display:block; }
.cap { font:italic 400 10.5px var(--font); fill:var(--model-muted); }
.band { stroke:none; }
.band.b-trk { fill:color-mix(in srgb, var(--task-cls) 13%, transparent); } .band.b-pid { fill:color-mix(in srgb, var(--model-muted) 13%, transparent); }
.band.b-em { fill:color-mix(in srgb, var(--gold, #b98a2f) 26%, transparent); } .band.b-coil { fill:color-mix(in srgb, var(--ink) 55%, transparent); }
.band.b-had { fill:color-mix(in srgb, var(--model-accent) 17%, transparent); } .band.b-mu { fill:color-mix(in srgb, var(--task-seg, #2e8b6f) 24%, transparent); }
.ln { font:700 11px var(--font); fill:var(--model-fg); } .ls { font:400 10px var(--font); fill:var(--model-muted); }
.pn { font:italic 700 14px var(--font); fill:var(--ink); }
.trk { stroke:var(--ink); stroke-width:2.2; } .inv { stroke:var(--model-muted); stroke-width:1.3; stroke-dasharray:3 4; }
.pt.e .blob, .pt.g .blob { fill:var(--gold, #b98a2f); } .pt.pi .blob { fill:var(--model-accent); }
.pt.m .trk { stroke:var(--task-seg, #2e8b6f); }
</style>
