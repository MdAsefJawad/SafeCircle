import type { Config } from 'tailwindcss';
const config: Config = { content: ['./app/**/*.{ts,tsx}', './components/**/*.{ts,tsx}'], theme: { extend: { colors: { ink: '#18243a', muted: '#68768b', teal: '#157f78', mint: '#e9f7f3', lavender: '#f0edff', paper: '#f7f9fc' }, boxShadow: { soft: '0 18px 55px rgba(24,36,58,.08)' } } }, plugins: [] };
export default config;
