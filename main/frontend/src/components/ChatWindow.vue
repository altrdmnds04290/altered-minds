<template>
  <div class="flex h-full flex-col rounded-3xl bg-smoke/70 p-4 shadow-inner">
    <div class="mb-3 flex items-center gap-3 rounded-2xl bg-smoke/90 p-3">
      <img :src="partner.avatar" :alt="partner.name" class="h-12 w-12 rounded-full border border-amber-300 object-cover" />
      <div>
        <p class="text-sm uppercase tracking-widest text-amber-200">SoulSync Active</p>
        <h2 class="text-lg font-semibold">{{ partner.name }}</h2>
      </div>
    </div>

    <div class="flex-1 space-y-3 overflow-y-auto rounded-2xl bg-black/30 p-3">
      <div v-for="message in conversation" :key="message.id" :class="bubbleClasses(message.isUser)">
        <p class="text-xs uppercase tracking-[0.3em] text-amber-200">{{ message.isUser ? 'You' : partner.name }}</p>
        <p class="text-sm leading-relaxed">{{ message.text }}</p>
      </div>
    </div>

    <form class="mt-4 flex items-center gap-3" @submit.prevent="handleSubmit">
      <input
        v-model="draft"
        type="text"
        placeholder="Send a hazy whisper…"
        class="flex-1 rounded-full bg-black/50 px-4 py-2 text-sm text-white placeholder-haze focus:outline-none"
      />
      <button type="submit" class="rounded-full bg-ember px-5 py-2 text-xs font-semibold uppercase tracking-[0.4em]">
        Send
      </button>
    </form>
  </div>
</template>

<script lang="ts" setup>
import { computed, ref, toRefs, watch } from 'vue';

interface Message {
  id: number;
  text: string;
  isUser: boolean;
}

interface Partner {
  name: string;
  avatar: string;
}

const props = defineProps<{
  partner: Partner;
  conversation: Message[];
}>();

const emit = defineEmits<{
  (event: 'send', value: string): void;
}>();

const { partner, conversation } = toRefs(props);
const draft = ref('');

const bubbleClasses = computed(
  () => (fromUser: boolean) =>
    `w-4/5 rounded-3xl border border-amber-400/40 bg-black/40 p-3 text-sm leading-relaxed shadow-lg ${
      fromUser ? 'ml-auto text-right' : 'text-left'
    }`
);

const handleSubmit = () => {
  if (!draft.value.trim()) return;
  emit('send', draft.value.trim());
  draft.value = '';
};

watch(draft, (value) => {
  if (value.length > 280) {
    draft.value = value.slice(0, 280);
  }
});
</script>
