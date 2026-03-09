<template>
  <div class="grid gap-4">
    <ProfileCard
      v-for="profile in profiles"
      :key="profile.id"
      v-bind="profile"
      class="transition-transform duration-500 hover:scale-[1.02]"
    >
      <div class="flex gap-3">
        <button class="w-full rounded-full bg-rose-500 py-2 text-sm font-semibold uppercase tracking-[0.3em] shadow-lg">
          Smoke Kiss
        </button>
        <button class="w-full rounded-full bg-emerald-500 py-2 text-sm font-semibold uppercase tracking-[0.3em] shadow-lg">
          Spark Match
        </button>
      </div>
    </ProfileCard>
  </div>
</template>

<script lang="ts" setup>
import ProfileCard from './ProfileCard.vue';

interface SwipeProfile {
  id: number;
  name: string;
  avatar: string;
  location: string;
  bio: string;
  tags: string[];
}

const profiles: SwipeProfile[] = [
  {
    id: 1,
    name: 'Nova Ember',
    avatar: 'https://avatars.dicebear.com/api/avataaars/nova.svg',
    location: 'Denver · Hybrid Alchemist',
    bio: 'Cultivates rare terpene bouquets. Looking for co-adventurers to explore secret smoke lounges and celestial hikes.',
    tags: ['Sativa Seeker', 'Event Host', 'Psytrance', '420 Friendly']
  },
  {
    id: 2,
    name: 'Marley Quinn',
    avatar: 'https://avatars.dicebear.com/api/avataaars/marley.svg',
    location: 'Portland · Creative Mystic',
    bio: 'Infuses art with smoke rituals. Manifesting a collaborator for live resin painting nights and meme alchemy.',
    tags: ['Artist', 'Giggly', 'Meme Lord', 'Moon Bath']
  }
];
</script>
