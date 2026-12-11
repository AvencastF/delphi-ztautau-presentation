<script setup>
// Cover scene, full bleed: e+ e- -> Z -> tau+ tau-, replayed every 8 s. The beams arrive, the Z flashes,
// the two taus fly out and decay, their spins precess while a link pulses between them.
// A schematic, not to scale. In print/export the scene is still: the default state of every element is the
// finished event, and the animations only run with the class `live`.
import { onMounted, ref } from 'vue'
import { onSlideEnter, useNav } from '@slidev/client'

const live = ref(false)
const run = ref(0)
const { isPrintMode } = useNav()
onMounted(() => { live.value = !isPrintMode.value && !/[?&](print|export)/.test(location.href) })
onSlideEnter(() => { if (live.value) run.value++ })

const Z = [690, 270]
const rings = [58, 104, 150, 196, 242, 300]
// 15 marks on the outer ring, one per coefficient of the spin density matrix
const marks = Array.from({ length: 15 }, (_, i) => {
  const a = (-78 + i * 11.2) * Math.PI / 180
  return { x: Z[0] + 242 * Math.cos(a), y: Z[1] + 242 * Math.sin(a), d: (i * 0.22).toFixed(2) + 's' }
})
// sparks of the collision
const sparks = Array.from({ length: 18 }, (_, i) => {
  const a = (i * 20 + (i % 2 ? 7 : 0)) * Math.PI / 180, r0 = 22, r1 = i % 3 ? 44 : 58
  return `M${(Z[0] + r0 * Math.cos(a)).toFixed(1)} ${(Z[1] + r0 * Math.sin(a)).toFixed(1)}L${(Z[0] + r1 * Math.cos(a)).toFixed(1)} ${(Z[1] + r1 * Math.sin(a)).toFixed(1)}`
}).join('')
</script>

<template>
  <svg :key="run" class="tau-art" :class="{ live }" viewBox="0 0 980 551" preserveAspectRatio="xMidYMid slice" role="img"
       aria-label="An electron and a positron collide and make a Z boson, which decays to two tau leptons with entangled spins">
    <defs>
      <radialGradient id="ta-glow" cx="50%" cy="50%" r="50%">
        <stop offset="0" stop-color="var(--burgundy)" stop-opacity=".30" />
        <stop offset=".55" stop-color="var(--burgundy)" stop-opacity=".08" />
        <stop offset="1" stop-color="var(--burgundy)" stop-opacity="0" />
      </radialGradient>
      <radialGradient id="ta-flash" cx="50%" cy="50%" r="50%">
        <stop offset="0" stop-color="#fff" stop-opacity="1" />
        <stop offset=".35" stop-color="var(--brass)" stop-opacity=".75" />
        <stop offset="1" stop-color="var(--brass)" stop-opacity="0" />
      </radialGradient>
      <linearGradient id="ta-fade" x1="390" x2="560" y1="0" y2="0" gradientUnits="userSpaceOnUse">
        <stop offset="0" stop-color="#000" /><stop offset="1" stop-color="#fff" />
      </linearGradient>
      <mask id="ta-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="980" height="551"><rect width="980" height="551" fill="url(#ta-fade)" /></mask>
      <linearGradient id="ta-tail-l" x1="0" x2="1"><stop offset="0" stop-color="var(--blue)" stop-opacity="0" /><stop offset="1" stop-color="var(--blue)" /></linearGradient>
      <linearGradient id="ta-tail-r" x1="1" x2="0"><stop offset="0" stop-color="var(--burgundy)" stop-opacity="0" /><stop offset="1" stop-color="var(--burgundy)" /></linearGradient>
      <filter id="ta-blur" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="3.2" /></filter>
      <marker id="ta-head" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto"><path d="M0 0 10 5 0 10z" fill="var(--burgundy)" /></marker>
      <path id="ta-link" d="M797 211 C 876 268, 826 404, 671 391" />
    </defs>

    <!-- detector layers -->
    <g mask="url(#ta-mask)">
      <g class="rings" fill="none" stroke="var(--brass)">
        <circle v-for="(r, i) in rings" :key="r" :cx="Z[0]" :cy="Z[1]" :r="r" :class="['ring', 'r' + i]"
                :stroke-width="i === 2 ? 1.3 : .75" :stroke-dasharray="i % 2 ? null : '2 6'" :stroke-opacity="i === 5 ? .3 : .55" />
      </g>
      <circle class="breath" :cx="Z[0]" :cy="Z[1]" r="118" fill="url(#ta-glow)" />
      <g fill="none" stroke="var(--brass)" stroke-width="2.2">
        <circle v-for="i in 3" :key="i" :class="['shock', 's' + i]" :cx="Z[0]" :cy="Z[1]" r="242" />
      </g>
      <circle v-for="(m, i) in marks" :key="i" class="mark" :cx="m.x" :cy="m.y" r="2.6" :style="{ '--d': m.d }" />
    </g>

    <!-- beams -->
    <g mask="url(#ta-mask)">
      <path class="beam" d="M392 270H676" /><path class="beam" d="M990 270H704" />
      <rect class="bunch bl" x="596" y="268.4" width="78" height="3.2" rx="1.6" fill="url(#ta-tail-l)" />
      <rect class="bunch br" x="706" y="268.4" width="78" height="3.2" rx="1.6" fill="url(#ta-tail-r)" />
    </g>
    <text x="548" y="260" class="lab muted">e⁻</text><text x="884" y="260" class="lab muted">e⁺</text>

    <!-- the event -->
    <g class="event">
      <path class="tau tp" d="M699 257 L807.7 102.1" /><path class="tau tm" d="M681 283 L572.3 437.9" />
      <circle class="pulse pp" cx="690" cy="270" r="4.2" /><circle class="pulse pm" cx="690" cy="270" r="4.2" />
      <g class="fan fp">
        <path class="pi" d="M807.7 102.1 Q 838 62, 868 6" /><path class="ga" d="M807.7 102.1 L 842 2" /><path class="ga" d="M807.7 102.1 L 853 4" />
        <path class="nu" d="M807.7 102.1 L 912 52" />
        <circle class="vtx" cx="807.7" cy="102.1" r="3.2" />
      </g>
      <g class="fan fm">
        <path class="pi" d="M572.3 437.9 Q 541 478, 512 546" /><path class="ga" d="M572.3 437.9 L 538 549" /><path class="ga" d="M572.3 437.9 L 527 548" />
        <path class="nu" d="M572.3 437.9 L 468 488" />
        <circle class="vtx" cx="572.3" cy="437.9" r="3.2" />
      </g>
      <text x="764" y="112" class="lab">τ⁺</text><text x="590" y="448" class="lab">τ⁻</text>
      <text x="918" y="52" class="nu-lab">ν</text><text x="452" y="494" class="nu-lab">ν̄</text>

      <g class="quantum">
        <use href="#ta-link" class="link glow" /><use href="#ta-link" class="link" /><use href="#ta-link" class="link flow" />
        <g v-if="live">
          <circle r="3.4" class="photon"><animateMotion dur="2.6s" repeatCount="indefinite" keyPoints="0;1" keyTimes="0;1" calcMode="linear"><mpath href="#ta-link" /></animateMotion></circle>
          <circle r="3.4" class="photon"><animateMotion dur="2.6s" repeatCount="indefinite" keyPoints="1;0" keyTimes="0;1" calcMode="linear"><mpath href="#ta-link" /></animateMotion></circle>
        </g>
        <g transform="translate(753.1 179.9) rotate(35)">
          <ellipse class="cone" cx="50" cy="0" rx="6" ry="19" />
          <g class="spin sa"><path d="M0 0H48" marker-end="url(#ta-head)" /></g>
        </g>
        <g transform="translate(626.9 360.1) rotate(35)">
          <ellipse class="cone" cx="50" cy="0" rx="6" ry="19" />
          <g class="spin sb"><path d="M0 0H48" marker-end="url(#ta-head)" /></g>
        </g>
      </g>
    </g>

    <!-- the Z -->
    <circle class="flash" :cx="Z[0]" :cy="Z[1]" r="78" fill="url(#ta-flash)" />
    <path class="sparks" :d="sparks" />
    <g class="znode">
      <circle :cx="Z[0]" :cy="Z[1]" r="15.5" fill="var(--cover-bg)" stroke="var(--cover-fg)" stroke-width="1.7" />
      <text :x="Z[0]" :y="Z[1] + 5.5" text-anchor="middle" class="z">Z</text>
    </g>
  </svg>
</template>

<style scoped>
.tau-art { position:absolute; inset:0; width:100%; height:100%; --T:8s; }
.lab { font:600 21px var(--font); fill:var(--cover-fg); }
.lab.muted { font-weight:500; font-size:17px; fill:var(--cover-muted); }
.z { font:650 15px var(--font); fill:var(--cover-fg); }
.nu-lab { font:italic 500 15px var(--font); fill:var(--cover-muted); }
.beam { stroke:var(--cover-muted); stroke-width:1.2; stroke-dasharray:5 5; opacity:.7; }
.bunch { opacity:0; }
.mark { fill:var(--brass); opacity:.55; }
.shock { opacity:0; transform-box:fill-box; transform-origin:center; }
.flash { opacity:0; transform-box:fill-box; transform-origin:center; }
.sparks { fill:none; stroke:var(--brass); stroke-width:1.5; stroke-linecap:round; opacity:0; transform-origin:690px 270px; }
.tau { stroke:var(--cover-fg); stroke-width:2.4; stroke-linecap:round; fill:none; stroke-dasharray:190; stroke-dashoffset:0; }
.pulse { fill:var(--cover-fg); opacity:0; }
.fan path { fill:none; stroke-linecap:round; stroke-dasharray:130; stroke-dashoffset:0; }
.fan .pi { stroke:var(--blue); stroke-width:1.7; }
.fan .ga { stroke:var(--brass); stroke-width:1; }
.fan .nu { stroke:var(--cover-muted); stroke-width:1.1; stroke-dasharray:2 5; }
.fan .vtx { fill:var(--cover-fg); }
.link { fill:none; stroke:var(--burgundy); stroke-width:1.2; stroke-opacity:.35; }
.link.glow { stroke-width:7; stroke-opacity:.16; filter:url(#ta-blur); }
.link.flow { stroke-width:1.9; stroke-opacity:.85; stroke-dasharray:3 13; stroke-linecap:round; }
.photon { fill:var(--burgundy); filter:url(#ta-blur); }
.cone { fill:none; stroke:var(--burgundy); stroke-width:.9; stroke-dasharray:2 3; opacity:.6; }
.spin path { stroke:var(--burgundy); stroke-width:3; stroke-linecap:round; fill:none; }
.ring.r0, .ring.r2, .ring.r4 { transform-box:fill-box; transform-origin:center; }
.breath { transform-box:fill-box; transform-origin:center; }

/* ---- motion: only with .live ---- */
.live .ring.r0 { animation:turn 46s linear infinite; }
.live .ring.r2 { animation:turn 90s linear infinite reverse; }
.live .ring.r4 { animation:turn 140s linear infinite; }
.live .rings { animation:rise 2.2s ease-out both; }
.live .beam { animation:beamflow 1.1s linear infinite, rise 1.4s ease-out both; }
.live .breath { animation:breathe 4s ease-in-out infinite; }
.live .mark { animation:blink 3.3s ease-in-out var(--d) infinite; }
.live .bl { animation:bunch-l var(--T) linear infinite; }
.live .br { animation:bunch-r var(--T) linear infinite; }
.live .flash { animation:flash var(--T) linear infinite; }
.live .sparks { animation:sparks var(--T) cubic-bezier(.1,.7,.3,1) infinite; }
.live .shock { animation:shock var(--T) cubic-bezier(.15,.6,.3,1) infinite; }
.live .shock.s2 { animation-delay:.32s; } .live .shock.s3 { animation-delay:.64s; }
.live .znode { animation:zbeat var(--T) linear infinite; transform-box:fill-box; transform-origin:center; }
.live .tau { animation:tau-draw var(--T) linear infinite; }
.live .pp { animation:fly-p var(--T) linear infinite; } .live .pm { animation:fly-m var(--T) linear infinite; }
.live .fan path { animation:fan-draw var(--T) linear infinite; }
.live .fan .nu { animation:fan-fade var(--T) linear infinite; }
.live .fan .vtx, .live .event text { animation:late var(--T) linear infinite; }
.live .quantum { animation:quantum var(--T) linear infinite; }
.live .link.flow { animation:flow 1.6s linear infinite; }
.live .sa { animation:precess 2.6s ease-in-out infinite alternate; }
.live .sb { animation:precess 2.6s ease-in-out infinite alternate; }
.live .cone { animation:conespin 1.3s linear infinite; }

@keyframes rise { from { opacity:0; } }
@keyframes turn { to { transform:rotate(360deg); } }
@keyframes beamflow { to { stroke-dashoffset:-10; } }
@keyframes breathe { 0%, 100% { transform:scale(.92); opacity:.75; } 50% { transform:scale(1.1); opacity:1; } }
@keyframes blink { 0%, 100% { opacity:.25; r:2.2px; } 12% { opacity:1; r:3.6px; } 30% { opacity:.25; r:2.2px; } }
@keyframes bunch-l { 0% { transform:translateX(-300px); opacity:0; } 2% { opacity:1; } 11.5% { transform:translateX(0); opacity:1; } 12.5%, 100% { transform:translateX(0); opacity:0; } }
@keyframes bunch-r { 0% { transform:translateX(300px); opacity:0; } 2% { opacity:1; } 11.5% { transform:translateX(0); opacity:1; } 12.5%, 100% { transform:translateX(0); opacity:0; } }
@keyframes flash { 0%, 11% { opacity:0; transform:scale(.15); } 12.5% { opacity:1; transform:scale(1); } 24% { opacity:0; transform:scale(2.6); } 100% { opacity:0; transform:scale(2.6); } }
@keyframes sparks { 0%, 12% { opacity:0; transform:scale(.3) rotate(0deg); } 13% { opacity:1; } 27% { opacity:0; transform:scale(3.4) rotate(14deg); } 100% { opacity:0; transform:scale(3.4) rotate(14deg); } }
@keyframes shock { 0%, 12% { opacity:0; transform:scale(.04); } 13% { opacity:.95; transform:scale(.06); } 46% { opacity:0; transform:scale(1.25); } 100% { opacity:0; transform:scale(1.25); } }
@keyframes zbeat { 0%, 11.5% { transform:scale(1); } 13% { transform:scale(1.35); } 20%, 100% { transform:scale(1); } }
@keyframes tau-draw { 0%, 12.5% { stroke-dashoffset:190; opacity:1; } 25% { stroke-dashoffset:0; opacity:1; } 91% { stroke-dashoffset:0; opacity:1; } 98%, 100% { stroke-dashoffset:0; opacity:0; } }
@keyframes fly-p { 0%, 12.5% { transform:translate(0, 0); opacity:0; } 13% { opacity:1; } 25% { transform:translate(117.7px, -167.9px); opacity:1; } 27%, 100% { transform:translate(117.7px, -167.9px); opacity:0; } }
@keyframes fly-m { 0%, 12.5% { transform:translate(0, 0); opacity:0; } 13% { opacity:1; } 25% { transform:translate(-117.7px, 167.9px); opacity:1; } 27%, 100% { transform:translate(-117.7px, 167.9px); opacity:0; } }
@keyframes fan-draw { 0%, 25% { stroke-dashoffset:130; opacity:1; } 33% { stroke-dashoffset:0; opacity:1; } 91% { stroke-dashoffset:0; opacity:1; } 98%, 100% { stroke-dashoffset:0; opacity:0; } }
@keyframes fan-fade { 0%, 26% { opacity:0; } 33%, 91% { opacity:1; } 98%, 100% { opacity:0; } }
@keyframes late { 0%, 24% { opacity:0; } 28%, 91% { opacity:1; } 98%, 100% { opacity:0; } }
@keyframes quantum { 0%, 31% { opacity:0; } 39%, 90% { opacity:1; } 97%, 100% { opacity:0; } }
@keyframes flow { to { stroke-dashoffset:-32; } }
@keyframes precess { from { transform:rotate(-24deg); } to { transform:rotate(24deg); } }
@keyframes conespin { to { stroke-dashoffset:-10; } }
@media (prefers-reduced-motion: reduce) { .live * { animation:none !important; } }
</style>
