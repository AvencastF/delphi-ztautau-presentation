<script setup>
// Background for the summary slide: end-on view of a barrel detector with one tau pair.
// Illustrative geometry only: not the DELPHI layout to scale, not a simulated event.
const CX = 800, CY = 36
const rings = [[52, .30], [120, .24], [200, .20], [290, .17], [390, .14], [500, .12], [620, .10], [750, .08]]
const ribs = [[120, 200, 28], [200, 290, 40], [290, 390, 54], [390, 500, 70], [500, 620, 86]].flatMap(([a, b, n]) =>
  Array.from({ length: n }, (_, i) => { const t = (i + .5) / n * Math.PI * 2; return [CX + a * Math.cos(t), CY + a * Math.sin(t), CX + b * Math.cos(t), CY + b * Math.sin(t)] }))
const dir = -0.2, ux = Math.cos(dir), uy = Math.sin(dir)
const P = s => [CX + ux * s, CY + uy * s]
const [ax, ay] = P(26), [bx, by] = P(-26)
// charged tracks, curved by the field, and neutrinos
const trackA = `M ${ax} ${ay} Q ${ax + 90} ${ay - 10} ${ax + 170} ${ay + 60}`
const trackB = `M ${bx} ${by} Q ${bx - 230} ${by + 40} ${bx - 420} ${by + 520}`
const nuA = [[ax, ay, ax + 170, ay - 40], [ax, ay, ax + 150, ay + 130]]
const nuB = [[bx, by, bx - 520, by + 170], [bx, by, bx - 150, by + 520]]
const wave = (() => { let d = ''; for (let i = 0; i <= 40; i++) { const s = -26 + 52 * i / 40, w = Math.sin(i / 40 * Math.PI * 4) * 7; d += `${i ? 'L' : 'M'} ${CX + ux * s - uy * w} ${CY + uy * s + ux * w} ` } return d })()
</script>

<template>
  <svg class="summary-art" viewBox="0 0 980 551" aria-hidden="true">
    <defs>
      <linearGradient id="sa-fade" x1="0" x2="1" y1="0" y2="0">
        <stop offset="0" stop-color="#fff" stop-opacity=".45" /><stop offset=".55" stop-color="#fff" stop-opacity="1" />
      </linearGradient>
      <mask id="sa-mask"><rect width="980" height="551" fill="url(#sa-fade)" /></mask>
    </defs>
    <g mask="url(#sa-mask)" fill="none">
      <circle v-for="([r, a], i) in rings" :key="i" :cx="CX" :cy="CY" :r="r" stroke="var(--ink)" :stroke-opacity="a" stroke-width="1" />
      <line v-for="(l, i) in ribs" :key="'r' + i" :x1="l[0]" :y1="l[1]" :x2="l[2]" :y2="l[3]" stroke="var(--ink)" stroke-opacity=".07" stroke-width=".8" />
      <line v-for="(l, i) in [...nuA, ...nuB]" :key="'n' + i" :x1="l[0]" :y1="l[1]" :x2="l[2]" :y2="l[3]" stroke="var(--ink)" stroke-opacity=".28" stroke-width="1.1" stroke-dasharray="5 5" />
      <path :d="trackA" stroke="var(--blue)" stroke-opacity=".6" stroke-width="2.2" />
      <path :d="trackB" stroke="var(--burgundy)" stroke-opacity=".5" stroke-width="2.2" />
      <path :d="wave" stroke="var(--brass)" stroke-opacity=".95" stroke-width="2" />
      <circle :cx="ax" :cy="ay" r="3.6" fill="var(--blue)" /><circle :cx="bx" :cy="by" r="3.6" fill="var(--burgundy)" />
    </g>
  </svg>
</template>

<style scoped>
.summary-art { position:absolute; left:-38px; top:-74px; width:980px; height:551px; z-index:0; pointer-events:none; }
</style>
