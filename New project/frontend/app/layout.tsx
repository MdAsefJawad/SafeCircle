import type { Metadata } from 'next';
import './globals.css';
import { Shell } from '../components/shell';
export const metadata: Metadata = { title: 'SafeCircle — a safer way to explore', description: 'Understand suspicious links and messages with clear, private checks.' };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en"><body><Shell>{children}</Shell></body></html>; }
