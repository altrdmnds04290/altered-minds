<template>
  <section class="space-y-8 px-6 py-10">
    <header class="space-y-3">
      <h2 class="text-3xl font-display uppercase tracking-[0.4em]">HighVibe Rituals</h2>
      <p class="text-sm text-haze">
        Reserve your spot in private smoke lounges, meme jams, and SoulMirror ceremonies. Inferno tier members receive priority
        access and exclusive loot drops.
      </p>
    </header>
    <div class="grid gap-4 md:grid-cols-2">
      <EventCard
        v-for="event in events"
        :key="event.title"
        v-bind="event"
      />
    </div>
  </section>
</template>

<script lang="ts" setup>
import EventCard from '../components/EventCard.vue';

const events = [
  {
    title: 'SoulMirror Ceremony',
    date: 'Thu, 9PM',
    location: 'Virtual Sanctum',
    description: 'Guided trance session with AI aura overlays. Limited to 50 Seekers.',
    vibe: 'Blaze Tier'
  },
  {
    title: 'Terpene Pairing Dinner',
    date: 'Sun, 7PM',
    location: 'Seattle · Secret Garden',
    description: 'Six-course infused dinner curated by Kai Redwood. Tokens unlock hidden menu.',
    vibe: 'Inferno Priority'
  }
];
</script>
