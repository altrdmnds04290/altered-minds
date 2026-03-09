import { createRouter, createWebHistory } from 'vue-router';
import Home from '../pages/Home.vue';
import Matches from '../pages/Matches.vue';
import Chat from '../pages/Chat.vue';
import Events from '../pages/Events.vue';
import Profile from '../pages/Profile.vue';

export const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'home', component: Home },
    { path: '/matches', name: 'matches', component: Matches },
    { path: '/chat', name: 'chat', component: Chat },
    { path: '/events', name: 'events', component: Events },
    { path: '/profile', name: 'profile', component: Profile }
  ]
});
