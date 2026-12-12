<script setup>
// How a decay reads a spin: for a tau spin pointing up, the direction of the analyser follows
// 1 + kappa cos(theta).  One panel per decay; particles fly out with that distribution and the outline
// is the distribution itself.  Still in print/export (particles at rest on their way out).
import { onMounted, ref } from 'vue'
import { useNav } from '@slidev/client'
defineProps({ step: { type: Number, default: 99 } })
const live = ref(false)
const { isPrintMode } = useNav()
onMounted(() => { live.value = !isPrintMode.value && !/[?&](print|export)/.test(location.href) })

const R = 74, N = 30
function angles(k) {                       // N directions with density 1 + k cos(theta) on the circle
  return Array.from({ length: N }, (_, i) => {
    const u = (i + 0.5) / N; let lo = 0, hi = Math.PI
    for (let j = 0; j < 40; j++) { const m = (lo + hi) / 2; (m + k * Math.sin(m)) / Math.PI < u ? lo = m : hi = m }
    return (i % 2 ? -1 : 1) * (lo + hi) / 2
  })
}
function outline(k) {
  let d = ''
  for (let i = 0; i <= 72; i++) { const t = i * Math.PI / 36, r = R * (1 + k * Math.cos(t)) / 2
    d += (i ? 'L' : 'M') + (r * Math.sin(t)).toFixed(1) + ' ' + (-r * Math.cos(t)).toFixed(1) }
  return d + 'Z'
}
const panels = [
  { on: 1, k: 1, kt: '1', name: 'τ → π ν', frac: '11%', what: 'the pion direction', tone: 'good', w: '1' },
  { on: 2, k: 0.46, kt: '0.46', name: 'τ → ρ ν', frac: '25%', what: 'the ρ direction alone', tone: 'weak', w: '0.21' },
  { on: 3, k: 1, kt: '1', name: 'τ → ρ ν → π π⁰ ν', frac: '25%', what: 'π and π⁰ measured separately', tone: 'good', pair: true, w: '1' },
  { on: 4, k: 0.33, kt: '0.33', name: 'τ → e νν,  μ νν', frac: '35%', what: 'the charged lepton', tone: 'weak', w: '0.11' },
].map(p => ({ ...p, d: outline(p.k), dots: angles(p.k).map((a, i) => ({
  x: 80 * Math.sin(a), y: -80 * Math.cos(a), delay: ((i * 7) % N) / N * 2.6, rest: 0.45 + 0.4 * ((i * 11) % N) / N })) }))
</script>

<template>
  <div class="ad" :class="{ live }">
    <div v-for="p in panels" :key="p.on" class="p" :class="[p.tone, { off: p.on > step }]">
      <svg viewBox="-84 -84 168 150" role="img" :aria-label="`${p.name}: analysing power ${p.kt}`">
        
        <path :d="p.d" class="shape" />
        <g v-for="(q, i) in p.dots" :key="i" class="dot" :style="{ '--x': q.x + 'px', '--y': q.y + 'px', '--rx': q.x * q.rest + 'px', '--ry': q.y * q.rest + 'px', animationDelay: q.delay + 's' }">
          <circle r="2.6" /><circle v-if="p.pair" r="1.7" cx="5" cy="3" class="second" />
        </g>
        <path d="M0 14 V-26" class="spin" /><path d="M0 -36 l-5.5 11 h11z" class="head" />
        <circle r="4.5" class="tau" />
      </svg>
      <b>κ = {{ p.kt }}</b>
      <strong>{{ p.name }}</strong>
      <span>{{ p.what }}</span>
      <em>{{ p.frac }} of decays · weight κ² = {{ p.w }}</em>
    </div>
  </div>
</template>

<style scoped>
.ad { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:14px; }
.p { display:flex; flex-direction:column; align-items:center; text-align:center; padding:4px 8px 8px; border-radius:9px; background:var(--model-panel); transition:opacity .45s; --c:var(--task-cls); }
.p.weak { --c:var(--model-accent); }
.p.off { opacity:.08; }
svg { width:100%; max-width:178px; height:auto; overflow:visible; }
.ring { fill:none; stroke:var(--model-muted); stroke-width:.6; stroke-dasharray:2 4; opacity:.5; }
.shape { fill:color-mix(in srgb, var(--c) 16%, transparent); stroke:var(--c); stroke-width:1.6; }
.spin { stroke:var(--model-fg); stroke-width:3; stroke-linecap:round; }
.head, .tau { fill:var(--model-fg); }
.dot circle { fill:var(--c); }
.dot .second { opacity:.6; }
.dot { transform:translate(var(--rx), var(--ry)); opacity:.75; }
.live .p:not(.off) .dot { animation:fly 2.6s linear infinite both; }
@keyframes fly { 0% { transform:translate(0, 0); opacity:0; } 12% { opacity:.9; } 80% { opacity:.8; } 100% { transform:translate(var(--x), var(--y)); opacity:0; } }
b { margin-top:-6px; font-size:23px; line-height:1; font-weight:700; letter-spacing:-.03em; color:var(--c); }
strong { margin-top:4px; font-size:14.5px; font-weight:650; color:var(--model-fg); white-space:nowrap; }
span { margin-top:2px; font-size:12px; line-height:1.3; color:var(--model-muted); }
em { margin-top:3px; font-size:12px; font-style:normal; font-weight:600; color:var(--c); }
@media (prefers-reduced-motion: reduce) { .live .dot { animation:none !important; } }
</style>
