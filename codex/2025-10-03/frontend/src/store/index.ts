import { defineStore } from 'pinia';

interface SubscriptionTier {
  name: string;
  price: string;
  perks: string[];
}

interface AppState {
  tokens: number;
  tier: string;
  tiers: SubscriptionTier[];
}

export const useAppStore = defineStore('app', {
  state: (): AppState => ({
    tokens: 1240,
    tier: 'Blaze',
    tiers: [
      { name: 'Free', price: '$0', perks: ['Daily Swipes', 'Event Discovery'] },
      { name: 'Spark', price: '$7.99', perks: ['Smoke Kiss x5', 'Priority Matches'] },
      { name: 'Ember', price: '$14.99', perks: ['Unlimited Chat', 'SoulMirror Insights'] },
      { name: 'Blaze', price: '$24.99', perks: ['VIP Events', 'Boost Slots'] },
      { name: 'Inferno', price: '$39.99', perks: ['Backstage Access', 'Token Multipliers'] }
    ]
  }),
  getters: {
    currentTier(state) {
      return state.tiers.find((tier) => tier.name === state.tier) ?? state.tiers[0];
    }
  },
  actions: {
    grantTokens(amount: number) {
      this.tokens += amount;
    },
    changeTier(tier: string) {
      this.tier = tier;
    }
  }
});
