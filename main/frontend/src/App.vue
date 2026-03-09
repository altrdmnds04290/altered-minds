<template>
  <div class="min-h-screen flex flex-col">
    <header class="px-6 py-4 bg-gradient-to-r from-ember to-phoenix shadow-lg">
      <div class="flex items-center justify-between">
        <h1 class="text-2xl font-display tracking-wide uppercase">HighVibe</h1>
        <nav class="flex gap-4 text-sm uppercase tracking-widest">
          <RouterLink v-for="link in links" :key="link.to" :to="link.to" class="hover:text-haze">
            {{ link.label }}
          </RouterLink>
        </nav>
      </div>
    </header>

    <main class="flex-1 bg-smoke/80">
      <RouterView />
    </main>

    <footer class="px-6 py-4 text-xs text-haze bg-smoke/90">
      Empire Network © {{ new Date().getFullYear() }} · Elevate your vibe, protect your heart.
    </footer>
  </div>
</template>

<script lang="ts" setup>
const links = [
  { to: '/', label: 'Home' },
  { to: '/matches', label: 'Matches' },
  { to: '/chat', label: 'Chat' },
  { to: '/events', label: 'Events' },
  { to: '/profile', label: 'Profile' }
];
</script>

<style scoped>
nav a.router-link-active {
  color: #facc15;
}
</style>
