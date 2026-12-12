<script setup>
// A tau pair from a Z: each tau flies about 2 mm and decays into one seen particle and unseen neutrinos.
</script>

<template>
  <svg class="sk" viewBox="0 0 360 250" role="img" aria-label="A Z boson decays to two tau leptons; each flies about 2 mm and decays">
    <line x1="20" x2="340" y1="125" y2="125" class="beam" />
    <text x="20" y="141" class="m">e⁻</text><text x="340" y="141" text-anchor="end" class="m">e⁺</text>
    <line x1="180" y1="125" x2="252" y2="77" class="tau" /><line x1="180" y1="125" x2="108" y2="173" class="tau" />
    <text x="224" y="114" class="t">τ⁺</text><text x="132" y="146" class="t">τ⁻</text>
    <line x1="252" y1="77" x2="338" y2="42" class="seen" /><line x1="252" y1="77" x2="330" y2="14" class="nu" />
    <line x1="108" y1="173" x2="22" y2="196" class="seen" /><line x1="108" y1="173" x2="34" y2="236" class="nu" /><line x1="108" y1="173" x2="60" y2="244" class="nu" />
    <text x="342" y="56" text-anchor="end" class="s">π⁺</text><text x="318" y="12" text-anchor="end" class="n">ν</text>
    <text x="20" y="188" class="s">μ⁻</text><text x="68" y="246" class="n">ν ν</text>
    <circle cx="180" cy="125" r="13" class="z" /><text x="180" y="130" text-anchor="middle" class="zt">Z</text>
    <circle cx="252" cy="77" r="3.4" class="v" /><circle cx="108" cy="173" r="3.4" class="v" />
    <path d="M190 103 L245 66" class="dim" /><text x="212" y="76" text-anchor="end" class="d">≈ 2 mm</text>
    <g transform="translate(206 208)">
      <line x1="0" x2="26" y1="0" y2="0" class="seen" /><text x="32" y="4" class="m">seen in the detector</text>
      <line x1="0" x2="26" y1="18" y2="18" class="nu" /><text x="32" y="22" class="m">neutrinos: not seen</text>
    </g>
  </svg>
</template>

<style scoped>
.sk { width:100%; height:auto; display:block; }
.beam { stroke:var(--model-muted); stroke-width:1.1; stroke-dasharray:5 4; }
.tau { stroke:var(--ink); stroke-width:3; }
.seen { stroke:var(--task-cls); stroke-width:2.4; }
.nu { stroke:var(--model-muted); stroke-width:1.4; stroke-dasharray:3 4; }
.dim { fill:none; stroke:var(--model-accent); stroke-width:1.2; }
.z { fill:var(--model-bg, #faf8f4); stroke:var(--ink); stroke-width:1.8; }
.zt { font:700 12px var(--font); fill:var(--ink); }
.v { fill:var(--ink); }
.d { font:600 12px var(--font); fill:var(--model-accent); }
.m { font:400 11.5px var(--font); fill:var(--model-muted); }
.t { font:italic 700 16px var(--font); fill:var(--ink); }
.s { font:italic 700 14px var(--font); fill:var(--task-cls); }
.n { font:italic 400 13px var(--font); fill:var(--model-muted); }
</style>
