<script setup>
// The tau pair from a Z at the pole, as a picture.  Top: the two spin configurations a spin-1 Z can
// make (both spins along the flight axis, or both against it) and their superposition.  Bottom: the tau
// axis sweeps between the beam and 90 degrees; the diagonal of C follows, with D = sin^2 / (1 + cos^2).
// Still in print/export (shown at 90 degrees).
import { computed, onMounted, onUnmounted, ref } from 'vue'
import { useNav } from '@slidev/client'
const props = defineProps({ step: { type: Number, default: 99 } })
const { isPrintMode } = useNav()
const theta = ref(90)
let frame = 0, t0 = 0
onMounted(() => {
  if (isPrintMode.value || /[?&](print|export)/.test(location.href) || matchMedia('(prefers-reduced-motion: reduce)').matches) return
  const tick = now => {
    if (!t0) t0 = now
    if (props.step >= 3) theta.value = 52 + 38 * Math.cos((now - t0) / 9000 * 2 * Math.PI)   // 90 -> 14 -> 90 degrees in 9 s
    else { theta.value = 90; t0 = now }
    frame = requestAnimationFrame(tick)
  }
  frame = requestAnimationFrame(tick)
})
onUnmounted(() => cancelAnimationFrame(frame))
const rad = computed(() => theta.value * Math.PI / 180)
const D = computed(() => Math.sin(rad.value) ** 2 / (1 + Math.cos(rad.value) ** 2))
const f = v => (v < 0 ? '−' : '+') + Math.abs(v).toFixed(2)
const chips = computed(() => [['nn', f(D.value), D.value], ['rr', f(-D.value), D.value], ['kk', '+1.00', 1]])
const ax = computed(() => ({ x: 92 * Math.cos(rad.value), y: -92 * Math.sin(rad.value) }))
const where = computed(() => theta.value > 80 ? 'maximally entangled' : theta.value < 25 ? 'nearly classical' : 'entangled')
</script>

<template>
  <div class="sm">
    <div class="configs" :class="{ off: step < 1 }">
      <div v-for="(dir, i) in [1, -1]" :key="i" :class="['cfg', 'c' + i]">
      <svg viewBox="0 0 250 74">
        <line x1="20" x2="230" y1="40" y2="40" class="fly" />
        <path d="M24 40 l9 -4.5 v9z M226 40 l-9 -4.5 v9z" class="flyh" />
        <circle cx="125" cy="40" r="11" class="z" /><text x="125" y="44" text-anchor="middle" class="zt">Z</text>
        <g v-for="(x, j) in [62, 188]" :key="j" :transform="`translate(${x} 40)`">
          <circle r="5" class="tau" />
          <g :transform="dir < 0 ? 'scale(-1 1)' : ''"><path d="M-17 -14 H11" class="spin" /><path d="M19 -14 l-10 -5 v10z" class="spinh" /></g>
          <text y="24" text-anchor="middle" class="lab">{{ j ? 'τ⁺' : 'τ⁻' }}</text>
        </g>
        <text x="125" y="12" text-anchor="middle" class="cap">{{ dir > 0 ? 'both spins along the flight axis' : 'both spins against it' }}</text>
      </svg>
      <p class="name"><LaTeX :formula="dir > 0 ? '\\tau^-_L\\,\\tau^+_R' : '\\tau^-_R\\,\\tau^+_L'" /><b :class="{ off: step < 4 }">{{ dir > 0 ? '57%' : '43%' }}</b></p>
      </div>
      <span class="plus" :class="{ off: step < 2 }">+</span>
    </div>
    <p class="both" :class="{ off: step < 2 }">a <b>superposition</b> of <LaTeX formula="\tau^-_L\tau^+_R" /> and <LaTeX formula="\tau^-_R\tau^+_L" />, not a mixture</p>

    <div class="sweep" :class="{ off: step < 3 }">
      <svg viewBox="-112 -110 224 220" class="scene">
        <line x1="-108" x2="108" y1="0" y2="0" class="beam" />
        <text x="-108" y="14" class="lab">e⁻</text><text x="108" y="14" text-anchor="end" class="lab">e⁺</text>
        <path :d="`M34 0 A34 34 0 0 0 ${34 * Math.cos(rad)} ${-34 * Math.sin(rad)}`" class="arc" />
        <text :x="46 * Math.cos(rad / 2)" :y="-46 * Math.sin(rad / 2) + 4" text-anchor="middle" class="ang">Θ</text>
        <line :x1="-ax.x" :y1="-ax.y" :x2="ax.x" :y2="ax.y" class="axis" />
        <circle :cx="ax.x" :cy="ax.y" r="5.5" class="tau" /><circle :cx="-ax.x" :cy="-ax.y" r="5.5" class="tau" />
        <text :x="ax.x * 1.14" :y="ax.y * 1.14 + 4" text-anchor="middle" class="lab b">τ⁺</text>
        <text :x="-ax.x * 1.14" :y="-ax.y * 1.14 + 4" text-anchor="middle" class="lab b">τ⁻</text>
        <circle r="8" class="z" />
      </svg>
      <div class="read">
        <h4>Θ = {{ Math.round(theta) }}° to the beam</h4>
        <div class="chips">
          <i v-for="c in chips" :key="c[0]" :style="{ '--w': c[2] }"><small>C<sub>{{ c[0] }}</sub></small><b><u v-for="(ch, k) in c[1]" :key="k" :class="{ dot: ch === '.' }">{{ ch }}</u></b></i>
        </div>
        <div class="meter"><i :style="{ width: D * 100 + '%' }"></i></div>
        <p><b>{{ where }}</b><span>1 at 90°, 0 along the beam</span></p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.sm { display:flex; flex-direction:column; gap:9px; }
.off { opacity:.07; }
.configs, .both, .sweep, .plus { transition:opacity .45s; }
.configs { position:relative; display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1fr); gap:34px; }
.cfg { padding:4px 0 5px; border-radius:8px; background:var(--model-panel); }
.cfg svg { width:100%; height:auto; display:block; }
.name { margin:2px 0 3px; display:flex; justify-content:center; align-items:baseline; gap:10px; font-size:17px; color:var(--model-fg); }
.name b { font-size:17px; font-weight:700; color:var(--model-accent); transition:opacity .45s; }
.c1 .name b { color:var(--task-cls); }
.plus { position:absolute; left:50%; top:50%; transform:translate(-50%, -62%); font-size:30px; font-weight:300; color:var(--model-accent); }
.fly { stroke:var(--model-muted); stroke-width:1; stroke-dasharray:3 4; } .flyh { fill:var(--model-muted); }
.z { fill:var(--model-bg, #fff); stroke:var(--model-fg); stroke-width:1.5; } .zt { font-size:11px; font-weight:700; fill:var(--model-fg); }
.tau { fill:var(--model-fg); }
.spin { stroke:var(--model-accent); stroke-width:3.4; stroke-linecap:round; } .spinh { fill:var(--model-accent); }
.c1 .spin { stroke:var(--task-cls); } .c1 .spinh { fill:var(--task-cls); }
.lab { font-size:11.5px; fill:var(--model-muted); } .lab.b { font-size:12.5px; font-weight:700; fill:var(--model-fg); }
.cap { font-size:11px; fill:var(--model-fg); font-weight:600; }
.both { margin:0; text-align:center; font-size:16px; color:var(--model-fg); }
.both b { color:var(--model-accent); }
.sweep { display:grid; grid-template-columns:minmax(0, 1.1fr) minmax(0, 1fr); gap:16px; overflow:hidden; align-items:center; margin-top:2px; padding:16px 16px 18px; border-radius:8px; background:var(--model-panel); }
.scene { width:100%; max-width:345px; height:auto; margin:0 auto; display:block; }
.beam { stroke:var(--model-muted); stroke-width:1.2; stroke-dasharray:5 4; }
.axis { stroke:var(--model-fg); stroke-width:2.4; }
.arc { fill:none; stroke:var(--model-accent); stroke-width:1.4; } .ang { font-size:12px; font-style:italic; fill:var(--model-accent); }
.read h4 { margin:0 0 6px; white-space:nowrap; font-size:12px; font-weight:700; letter-spacing:.06em; text-transform:uppercase; color:var(--model-muted); font-variant-numeric:tabular-nums; }
.chips { display:flex; gap:6px; }
.chips i { flex:1 1 0; min-width:0; white-space:nowrap; display:flex; flex-direction:column; align-items:center; gap:1px; padding:4px 0 5px; overflow:hidden; border-radius:5px; font-style:normal; font-size:16.5px; font-weight:700; font-variant-numeric:tabular-nums; color:var(--task-cls); background:color-mix(in srgb, var(--task-cls) calc(var(--w) * 20%), color-mix(in srgb, var(--model-muted) 12%, transparent)); }
.chips b { display:flex; font-weight:700; line-height:1.15; } .chips u { display:block; width:.6em; text-align:center; text-decoration:none; } .chips u.dot { width:.3em; }
.chips small { line-height:1.1; font-size:10.5px; font-weight:500; font-style:italic; color:var(--model-muted); } .chips sub { font-size:8px; }
.meter { height:5px; margin:8px 0 6px; border-radius:3px; background:color-mix(in srgb, var(--model-muted) 22%, transparent); }
.meter i { display:block; height:100%; border-radius:3px; background:var(--task-cls); }
.read { min-width:0; overflow:hidden; }
.read p { margin:0; } .read p b { display:block; height:22px; white-space:nowrap; font-size:15.5px; color:var(--task-cls); }
.read p span { display:block; margin-top:2px; font-size:12px; line-height:1.3; color:var(--model-muted); white-space:nowrap; }
</style>
