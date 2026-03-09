<template>
  <section class="grid gap-8 px-6 py-10 lg:grid-cols-[1fr_320px]">
    <div class="space-y-6">
      <ProfileCard v-bind="profile">
        <div class="flex flex-wrap gap-2 text-xs uppercase tracking-[0.3em] text-amber-200">
          <span class="rounded-full bg-emerald-500/20 px-3 py-1">Trust Level: 87%</span>
          <span class="rounded-full bg-amber-500/20 px-3 py-1">Shadow Audit: Clear</span>
        </div>
      </ProfileCard>
      <section class="space-y-3 rounded-3xl border border-amber-400/20 bg-black/40 p-5">
        <h3 class="text-sm uppercase tracking-[0.4em] text-amber-200">SoulMirror Insights</h3>
        <ul class="space-y-2 text-sm text-haze">
          <li>✨ Aura resonance peaks between 9-11PM social sessions.</li>
          <li>💫 Ideal match archetype: Cosmic Caretaker (Spark Tier+).</li>
          <li>🌀 Recommended quest: Attend Meme Forge Jam for +12 vibe.</li>
        </ul>
      </section>
    </div>
    <aside class="space-y-4 rounded-3xl border border-amber-400/20 bg-black/40 p-5">
      <h3 class="text-sm uppercase tracking-[0.4em] text-amber-200">Token Balance</h3>
      <div class="text-3xl font-display">1,240 HVT</div>
      <button class="w-full rounded-full bg-ember px-5 py-3 text-xs font-semibold uppercase tracking-[0.4em]">
        Upgrade to Inferno
      </button>
      <div class="space-y-2 text-xs text-haze">
        <p>• Blaze Tier perks unlocked.</p>
        <p>• 2x Smoke Kisses remaining today.</p>
        <p>• Daily quest streak: 7 days.</p>
      </div>
    </aside>
  </section>
</template>

<script lang="ts" setup>
import ProfileCard from '../components/ProfileCard.vue';

const profile = {
  name: 'Aster Vega',
  avatar: 'https://avatars.dicebear.com/api/avataaars/aster.svg',
  location: 'Austin · Ritual Designer',
  bio: 'Designs immersive smoke rituals blending biofeedback, sound baths, and meme magic. Manifesting a co-creator to expand the HighVibe universe.',
  tags: ['Hybrid', 'Sound Baths', 'SoulMirror Dev']
};
</script>
