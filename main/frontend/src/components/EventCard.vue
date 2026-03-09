<template>
  <article class="group relative overflow-hidden rounded-3xl border border-amber-400/20 bg-black/40 p-5 transition hover:border-amber-300/60">
    <div class="absolute inset-0 bg-gradient-to-tr from-amber-500/20 via-transparent to-amber-200/10 opacity-0 transition group-hover:opacity-100" />
    <div class="relative space-y-3">
      <h3 class="text-lg font-semibold">{{ title }}</h3>
      <p class="text-sm uppercase tracking-[0.3em] text-amber-200">{{ date }} · {{ location }}</p>
      <p class="text-sm text-haze">{{ description }}</p>
      <div class="flex items-center justify-between">
        <span class="text-xs uppercase tracking-[0.4em] text-amber-100">{{ vibe }}</span>
        <button class="rounded-full bg-ember px-4 py-1 text-xs font-semibold uppercase tracking-[0.4em]">
          RSVP
        </button>
      </div>
    </div>
  </article>
</template>

<script lang="ts" setup>
interface Props {
  title: string;
  date: string;
  location: string;
  description: string;
  vibe: string;
}

defineProps<Props>();
</script>
