'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { ArrowUpRight, Heart, LockKeyhole, ScanSearch, Shield, Sparkles } from 'lucide-react';
import { Brand } from './brand';
const links = [{ href: '/check', label: 'Check something', icon: ScanSearch }, { href: '/family', label: 'Family circle', icon: Heart }, { href: '/privacy', label: 'Privacy & security', icon: LockKeyhole }, { href: '/about', label: 'About SafeCircle', icon: Sparkles }];
export function Shell({ children }: { children: React.ReactNode }) {
  const path = usePathname();
  return <div className="min-h-screen bg-paper text-ink"><aside className="sidebar"><Brand /><p className="eyebrow mt-12 mb-4">YOUR SAFE SPACE</p><nav className="space-y-1" aria-label="Main navigation">{links.map(({ href, label, icon: Icon }) => <Link key={href} href={href} className={`nav-link ${path === href ? 'active' : ''}`}><Icon size={17}/>{label}</Link>)}</nav><div className="sidebar-note"><span className="flex h-9 w-9 items-center justify-center rounded-xl bg-white text-teal"><Shield size={17}/></span><p className="mt-4 text-sm font-semibold">Privacy comes first</p><p className="mt-1 text-xs leading-5 text-muted">Your checks stay yours. We don’t save your messages or links.</p><Link className="mt-3 inline-flex items-center gap-1 text-xs font-semibold text-teal" href="/privacy">How it works <ArrowUpRight size={13}/></Link></div><p className="sidebar-footer">A little more peace of mind, every day.</p></aside><header className="mobile-header"><Brand small/><Link href="/check" className="icon-button" aria-label="Check something"><ScanSearch size={19}/></Link></header><main className="main-content">{children}</main><footer className="mobile-footer"><Link href="/check"><ScanSearch size={18}/>Check</Link><Link href="/family"><Heart size={18}/>Family</Link><Link href="/privacy"><LockKeyhole size={18}/>Privacy</Link></footer></div>;
}
