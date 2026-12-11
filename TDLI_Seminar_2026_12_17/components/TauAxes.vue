<script setup>
// The reference frame of the measurement: k along the tau+, r in the production plane, n normal to it.
</script>

<template>
  <svg class="axes" viewBox="0 0 300 232" role="img" aria-label="Axes k, r and n defined by the beam and the tau direction">
    <defs>
      <marker id="ax-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto"><path d="M0 0 10 5 0 10z" fill="context-stroke" /></marker>
    </defs>
    <path d="M22 186 L196 186 L278 96 L104 96 Z" fill="var(--model-panel)" stroke="var(--model-line)" />
    <text x="32" y="180" class="m">production plane</text>
    <path d="M40 141 H262" stroke="var(--model-muted)" stroke-width="1.3" stroke-dasharray="5 4" marker-end="url(#ax-a)" />
    <text x="236" y="134" class="m">e⁻ beam</text>
    <path d="M150 141 L212 110" stroke="var(--ink)" stroke-width="2.6" marker-end="url(#ax-a)" />
    <text x="217" y="108" class="k">k</text><text x="228" y="108" class="m">(τ⁺ direction)</text>
    <path d="M150 141 L186 172" stroke="var(--blue)" stroke-width="2.6" marker-end="url(#ax-a)" />
    <text x="190" y="182" class="k" fill="var(--blue)">r</text>
    <path d="M150 141 V56" stroke="var(--model-accent)" stroke-width="2.6" marker-end="url(#ax-a)" />
    <text x="157" y="58" class="k" fill="var(--model-accent)">n</text><text x="170" y="58" class="m">(normal to the plane)</text>
    <circle cx="150" cy="141" r="3.6" fill="var(--ink)" />
  </svg>
</template>

<style scoped>
.axes { width:100%; height:auto; display:block; }
.m { font:400 11.5px var(--font); fill:var(--model-muted); }
.k { font:italic 700 17px var(--font); fill:var(--ink); }
</style>
