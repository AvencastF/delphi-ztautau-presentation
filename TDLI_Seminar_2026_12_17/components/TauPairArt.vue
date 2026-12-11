<script setup>
// Cover drawing: e+ e- -> Z -> tau+ tau-, the two spins as arrows joined by a correlation band.
// A schematic, not to scale.
</script>

<template>
  <svg class="tau-art" viewBox="0 0 460 551" role="img" aria-label="An electron and a positron make a Z boson, which decays to two tau leptons with correlated spins">
    <defs>
      <radialGradient id="ta-glow" cx="50%" cy="50%" r="50%">
        <stop offset="0" stop-color="var(--burgundy)" stop-opacity=".22" />
        <stop offset="1" stop-color="var(--burgundy)" stop-opacity="0" />
      </radialGradient>
      <marker id="ta-head" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0 0 10 5 0 10z" fill="var(--burgundy)" />
      </marker>
    </defs>
    <g fill="none" stroke="var(--brass)" stroke-opacity=".55">
      <circle v-for="r in [58, 104, 150, 196, 242]" :key="r" cx="230" cy="276" :r="r" :stroke-width="r === 150 ? 1.2 : .7" :stroke-dasharray="r % 92 === 58 ? '2 5' : null" />
    </g>
    <circle cx="230" cy="276" r="92" fill="url(#ta-glow)" />
    <!-- beams -->
    <g stroke="var(--cover-muted)" stroke-width="1.3" stroke-dasharray="5 5">
      <path d="M18 276H200" /><path d="M442 276H260" />
    </g>
    <text x="24" y="264" class="lab muted">e⁻</text><text x="416" y="264" class="lab muted">e⁺</text>
    <!-- Z -->
    <circle cx="230" cy="276" r="15" fill="var(--cover-bg)" stroke="var(--cover-fg)" stroke-width="1.6" />
    <text x="230" y="281.5" text-anchor="middle" class="z">Z</text>
    <!-- taus -->
    <g stroke="var(--cover-fg)" stroke-width="2.2" stroke-linecap="round">
      <path d="M241 264 344 118" /><path d="M219 288 116 434" />
    </g>
    <text x="306" y="112" class="lab">τ⁺</text><text x="128" y="452" class="lab">τ⁻</text>
    <!-- spins -->
    <g stroke="var(--burgundy)" stroke-width="2.6" marker-end="url(#ta-head)">
      <path d="M322 178 368 146" /><path d="M138 374 92 406" />
    </g>
    <path d="M345 162C300 250 205 300 115 390" stroke="var(--burgundy)" stroke-opacity=".42" stroke-width="1.3" stroke-dasharray="1.5 5" fill="none" />
    <!-- decay products -->
    <g stroke="var(--blue)" stroke-width="1.2" stroke-linecap="round">
      <path d="M344 118 392 34" /><path d="M344 118 418 78" /><path d="M116 434 68 518" /><path d="M116 434 42 474" />
    </g>
    <g stroke="var(--cover-muted)" stroke-width="1" stroke-dasharray="2 4">
      <path d="M344 118 360 22" /><path d="M116 434 100 530" />
    </g>
    <text x="364" y="20" class="nu">ν</text><text x="86" y="546" class="nu">ν</text>
  </svg>
</template>

<style scoped>
.tau-art { position:absolute; inset:0; width:100%; height:100%; }
.lab { font:600 21px var(--font); fill:var(--cover-fg); }
.lab.muted { font-weight:500; font-size:17px; fill:var(--cover-muted); }
.z { font:650 15px var(--font); fill:var(--cover-fg); }
.nu { font:italic 500 15px var(--font); fill:var(--cover-muted); }
</style>
