import Logo from "./Logo";
import NavItem from "./NavItem";
import { navigation } from "@/constants/navigation";
import { ChevronLeft, ChevronRight, CircleCheck } from "lucide-react";

export default function Sidebar({ compact = false, onToggle }: { compact?: boolean; onToggle?: () => void }) {
  return (
    <aside
      className={`relative flex h-full min-h-0 flex-col border-r border-slate-800/80 bg-[linear-gradient(155deg,#172841_0%,#102036_55%,#18233b_100%)] px-3 py-5 text-slate-300 shadow-2xl shadow-slate-900/15 transition-[width] duration-300 lg:m-4 lg:h-[calc(100vh-2rem)] lg:rounded-2xl lg:border ${compact ? "w-20 lg:w-20" : "w-72 lg:w-72"}`}
    >
      <div className="flex items-center justify-between px-2">
        <Logo compact={compact} />
        {onToggle && <button onClick={onToggle} className="focus-ring hidden size-8 items-center justify-center rounded-lg text-slate-400 transition hover:bg-slate-100 hover:text-slate-700 lg:inline-flex" aria-label={compact ? "Expand navigation" : "Collapse navigation"}>
          {compact ? <ChevronRight size={17} /> : <ChevronLeft size={17} />}
        </button>}
      </div>

      <nav className="mt-9 flex flex-col gap-1" aria-label="Primary navigation">
        {navigation.map((item) => (
          <NavItem key={item.href} {...item} compact={compact} />
        ))}
      </nav>

      <div className="mt-auto px-1 pt-6">
        <div className={`rounded-xl bg-white/[0.06] p-3 ring-1 ring-inset ring-white/10 ${compact ? "flex justify-center" : ""}`}>
          <div className="flex items-center gap-2 text-emerald-400">
            <CircleCheck size={16} />
            {!compact && <span className="text-xs font-semibold">Agent systems online</span>}
          </div>
          {!compact && <p className="mt-1 text-xs text-slate-400">Batey AI is ready to help.</p>}
        </div>
      </div>
    </aside>
  );
}
