<template>
  <div class="relative overflow-hidden rounded-3xl bg-gradient-to-br from-smoke to-ember/40 p-6 shadow-xl">
    <div class="absolute inset-0 opacity-20 bg-[radial-gradient(circle_at_top,#facc15,transparent)]" />
    <div class="relative flex flex-col gap-4">
      <div class="flex items-center gap-3">
        <img :src="avatar" :alt="name" class="h-14 w-14 rounded-full border-2 border-amber-400 object-cover" />
        <div>
          <h3 class="text-xl font-semibold">{{ name }}</h3>
          <p class="text-sm text-haze">{{ location }}</p>
        </div>
      </div>
      <p class="text-sm leading-relaxed text-haze">
        {{ bio }}
      </p>
      <ul class="flex flex-wrap gap-2 text-xs uppercase tracking-widest text-amber-200">
        <li v-for="tag in tags" :key="tag" class="rounded-full border border-amber-400/60 px-3 py-1">
          {{ tag }}
        </li>
      </ul>
      <slot />
    </div>
  </div>
</template>

<script lang="ts" setup>
interface Props {
  name: string;
  avatar: string;
  location: string;
  bio: string;
  tags: string[];
}

defineProps<Props>();
</script>
