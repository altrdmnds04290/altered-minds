<template>
  <section class="space-y-8 px-6 py-10">
    <header class="space-y-3">
      <h2 class="text-3xl font-display uppercase tracking-[0.4em]">Your Sparked Connections</h2>
      <p class="text-sm text-haze">
        Manage ongoing matches, drop Smoke Kisses to boost chemistry, or spend tokens to unlock deeper SoulMirror reveals.
      </p>
    </header>
    <div class="grid gap-4 md:grid-cols-2">
      <ProfileCard
        v-for="match in matches"
        :key="match.id"
        v-bind="match"
      >
        <div class="flex items-center justify-between text-xs uppercase tracking-[0.4em] text-amber-200">
          <span>Sync {{ match.syncScore }}%</span>
          <button class="rounded-full border border-amber-300 px-3 py-1">Reveal Insight</button>
        </div>
      </ProfileCard>
    </div>
  </section>
</template>

<script lang="ts" setup>
import ProfileCard from '../components/ProfileCard.vue';

interface MatchProfile {
  id: number;
  name: string;
  avatar: string;
  location: string;
  bio: string;
  tags: string[];
  syncScore: number;
}

const matches: MatchProfile[] = [
  {
    id: 11,
    name: 'Lyra Mist',
    avatar: 'https://avatars.dicebear.com/api/avataaars/lyra.svg',
    location: 'Los Angeles · Vaporwave DJ',
    bio: 'Runs midnight pool parties with terpene-infused playlists. Seeking fellow cosmic romantics.',
    tags: ['DJ', 'Hybrid', 'Night Owl'],
    syncScore: 92
  },
  {
    id: 12,
    name: 'Kai Redwood',
    avatar: 'https://avatars.dicebear.com/api/avataaars/kai.svg',
    location: 'Seattle · Grow Architect',
    bio: 'Designs smart grow houses. Loves hiking micro-dosed ridges at sunrise.',
    tags: ['Grower', 'Sativa', 'Outdoors'],
    syncScore: 88
  }
];
</script>
