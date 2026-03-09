<template>
  <section class="grid h-full min-h-[70vh] gap-6 px-6 py-10 lg:grid-cols-[320px_1fr]">
    <aside class="space-y-3 rounded-3xl border border-amber-400/20 bg-black/40 p-4">
      <h3 class="text-sm uppercase tracking-[0.4em] text-amber-200">SoulSync Threads</h3>
      <ul class="space-y-2">
        <li
          v-for="thread in threads"
          :key="thread.id"
          class="cursor-pointer rounded-2xl bg-black/30 px-4 py-3 text-sm shadow-inner hover:bg-black/50"
        >
          <p class="font-semibold">{{ thread.partner }}</p>
          <p class="text-xs text-haze">{{ thread.lastMessage }}</p>
        </li>
      </ul>
    </aside>
    <ChatWindow :partner="activePartner" :conversation="conversation" @send="handleSend" />
  </section>
</template>

<script lang="ts" setup>
import { reactive } from 'vue';
import ChatWindow from '../components/ChatWindow.vue';

const threads = [
  { id: 1, partner: 'Nova Ember', lastMessage: 'See you at the lounge?' },
  { id: 2, partner: 'Lyra Mist', lastMessage: 'Uploading the playlist now 🔥' },
  { id: 3, partner: 'Ganja Oracle', lastMessage: 'Ready for the meme drop?' }
];

const activePartner = reactive({
  name: 'Nova Ember',
  avatar: 'https://avatars.dicebear.com/api/avataaars/nova.svg'
});

const conversation = reactive([
  { id: 1, text: 'The SoulMirror says our auras sync at 92%.', isUser: false },
  { id: 2, text: 'Then we owe it to the universe to test that smoke chemistry.', isUser: true },
  { id: 3, text: 'Meet me at the Glow Lounge at 10. Terpene flight is on me.', isUser: false }
]);

const handleSend = (message: string) => {
  conversation.push({ id: Date.now(), text: message, isUser: true });
};
</script>
