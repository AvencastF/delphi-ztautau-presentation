<script setup>
defineProps(['series', 'speaker', 'affiliation', 'date', 'team'])
</script>

<template>
  <main class="slidev-layout faculty faculty-cover">
    <div class="art"><slot name="art" /></div>
    <div class="cover-copy">
      <p class="eyebrow">{{ series }}</p>
      <slot />
      <div class="byline"><strong>{{ speaker }}</strong><span>{{ affiliation }}</span></div>
      <time>{{ date }}</time>
      <p v-if="team" class="team">with <template v-for="(n, i) in team.split(', ')" :key="n"><span>{{ n }}</span>{{ i < team.split(', ').length - 1 ? ', ' : '' }}</template></p>
    </div>
  </main>
</template>
