import { ShieldCheck } from 'lucide-react';
export function Brand({ small = false }: { small?: boolean }) { return <a href="/" className="flex items-center gap-2.5" aria-label="SafeCircle home"><span className="brand-mark"><ShieldCheck size={small ? 19 : 22} strokeWidth={2.3} /></span><span className="font-semibold tracking-[-.04em] text-ink">SafeCircle</span></a>; }
