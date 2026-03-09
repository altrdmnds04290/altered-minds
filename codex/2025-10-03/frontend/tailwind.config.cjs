module.exports = {
  content: ['./index.html', './src/**/*.{vue,ts,tsx}'],
  theme: {
    extend: {
      colors: {
        ember: '#ff5f1f',
        smoke: '#1f2937',
        haze: '#9ca3af',
        phoenix: '#f97316'
      },
      fontFamily: {
        display: ['"Zen Dots"', 'cursive'],
        body: ['"Inter"', 'sans-serif']
      }
    }
  },
  plugins: []
};
