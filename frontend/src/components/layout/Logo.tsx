function BateyMark({ className = "" }: { className?: string }) {
  return <svg viewBox="0 0 42 42" className={className} fill="none" aria-hidden="true"><path d="M9 14.5C9 10.9 11.9 8 15.5 8h11C30.1 8 33 10.9 33 14.5v7C33 25.1 30.1 28 26.5 28h-7.1L13 33v-5.6C10.6 26.2 9 24 9 21.5v-7Z" fill="currentColor" opacity=".18" /><path d="M12 14.6c0-2.2 1.8-4 4-4h10c2.2 0 4 1.8 4 4v6.3c0 2.2-1.8 4-4 4h-7.4L14.4 29v-4.8c-1.5-.7-2.4-2-2.4-3.7v-5.9Z" stroke="currentColor" strokeWidth="2.4" strokeLinejoin="round" /><path d="M17 18.2h.1M21 18.2h.1M25 18.2h.1" stroke="currentColor" strokeWidth="2.8" strokeLinecap="round" /></svg>;
}

export { BateyMark };

export default function Logo({ compact = false }: { compact?: boolean }) {
  return <div className="flex items-center gap-3 overflow-hidden"><div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-[#dce8ff] text-[#1e4f9a] shadow-sm shadow-black/10"><BateyMark className="h-6 w-6" /></div>{!compact && <div className="min-w-0"><h2 className="text-base font-semibold tracking-tight text-white">Batey AI</h2><p className="text-xs text-slate-400">Customer intelligence</p></div>}</div>;
}
