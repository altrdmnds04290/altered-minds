<template>
  <section class="space-y-4">
    <article
      v-for="meme in memes"
      :key="meme.id"
      class="rounded-3xl border border-amber-400/10 bg-black/40 p-4 shadow-lg"
    >
      <header class="mb-2 flex items-center gap-3">
        <img :src="meme.creatorAvatar" :alt="meme.creator" class="h-10 w-10 rounded-full border border-amber-300" />
        <div>
          <h4 class="text-sm font-semibold">{{ meme.creator }}</h4>
          <p class="text-xs text-haze">{{ meme.postedAgo }}</p>
        </div>
      </header>
      <p class="text-sm leading-relaxed text-haze">{{ meme.caption }}</p>
      <img v-if="meme.image" :src="meme.image" :alt="meme.caption" class="mt-3 w-full rounded-2xl object-cover" />
      <footer class="mt-3 flex items-center gap-4 text-xs uppercase tracking-[0.3em] text-amber-200">
        <span>🔥 {{ meme.reactions.fire }}</span>
        <span>💨 {{ meme.reactions.smoke }}</span>
        <span>💚 {{ meme.reactions.vibe }}</span>
      </footer>
    </article>
  </section>
</template>

<script lang="ts" setup>
interface MemeReaction {
  fire: number;
  smoke: number;
  vibe: number;
}

interface Meme {
  id: number;
  creator: string;
  creatorAvatar: string;
  postedAgo: string;
  caption: string;
  image?: string;
  reactions: MemeReaction;
}

const memes: Meme[] = [
  {
    id: 1,
    creator: 'Blunt Bard',
    creatorAvatar: 'https://avatars.dicebear.com/api/avataaars/bard.svg',
    postedAgo: '15 min ago',
    caption: 'When the terps hit harder than your crush leaving you on read.',
    image: 'https://images.unsplash.com/photo-1523906834658-6e24ef2386f9?auto=format&fit=crop&w=600&q=80',
    reactions: { fire: 128, smoke: 312, vibe: 97 }
  },
  {
    id: 2,
    creator: 'Ganja Oracle',
    creatorAvatar: 'https://avatars.dicebear.com/api/avataaars/oracle.svg',
    postedAgo: '1 hr ago',
    caption: 'Swipe until the Phoenix whispers “they’re the one.”',
    reactions: { fire: 256, smoke: 144, vibe: 220 }
  }
];
</script>
