import type { Config } from 'tailwindcss';

const config: Config = {
  content: [
    './app/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        background: {
          primary: '#000000',
          secondary: '#0A0A0A',
          tertiary: '#1A1A1A',
        },
        text: {
          primary: '#FFFFFF',
          secondary: '#A0A0A0',
          tertiary: '#6B6B6B',
        },
        border: {
          primary: '#2A2A2A',
          secondary: '#1A1A1A',
        },
      },
    },
  },
  plugins: [],
};

export default config;
