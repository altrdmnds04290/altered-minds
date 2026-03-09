<template>
  <section class="space-y-10 px-6 py-10">
    <div class="grid gap-6 lg:grid-cols-2">
      <div class="space-y-4">
        <h2 class="text-4xl font-display uppercase tracking-[0.4em] gradient-text">Light up your love loop</h2>
        <p class="max-w-xl text-sm text-haze">
          HighVibe fuses cannabis culture with AI-guided attraction. Swipe through aura-rich profiles, drop Smoke Kisses, and let
          the Empire’s SoulMirror whisper who syncs with your rhythm.
        </p>
        <div class="flex flex-wrap gap-3">
          <button class="rounded-full bg-emerald-500 px-6 py-3 text-xs font-semibold uppercase tracking-[0.4em]">
            Enter Spark Tier
          </button>
          <button class="rounded-full border border-amber-400/60 px-6 py-3 text-xs font-semibold uppercase tracking-[0.4em]">
            Explore Events
          </button>
        </div>
      </div>
      <div class="rounded-3xl border border-amber-400/20 bg-black/40 p-6 shadow-xl">
        <MatchSwipe />
      </div>
    </div>

    <div class="grid gap-6 lg:grid-cols-3">
      <div class="lg:col-span-2">
        <h3 class="mb-3 text-sm uppercase tracking-[0.4em] text-amber-200">Empire Meme Stream</h3>
        <MemeFeed />
      </div>
      <aside class="space-y-3 rounded-3xl border border-amber-400/20 bg-black/40 p-4">
        <h3 class="text-sm uppercase tracking-[0.4em] text-amber-200">Tonight’s Rituals</h3>
        <EventCard
          title="Glow Lounge Takeover"
          date="Fri, 10PM"
          location="Denver • Secret Loft"
          description="VIP smoke lounge with live DJ, terpene pairing bar, and exclusive SoulMirror overlays."
          vibe="Inferno Tier Priority"
        />
        <EventCard
          title="Meme Forge Jam"
          date="Sat, 8PM"
          location="Virtual"
          description="Collaborative meme creation sprint led by Altered Minds creators. Tokens + features awarded."
          vibe="Spark+"
        />
      </aside>
    </div>
  </section>
</template>

<script lang="ts" setup>
import MatchSwipe from '../components/MatchSwipe.vue';
import MemeFeed from '../components/MemeFeed.vue';
import EventCard from '../components/EventCard.vue';
</script>
