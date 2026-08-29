import { Bell, ChevronDown, Command, Plus, Search, Sparkles } from "lucide-react";

export default function Navbar() {
  return (
    <header className="app-surface mx-4 mt-4 flex h-[76px] items-center justify-between rounded-2xl px-4 sm:px-6">
      <div>
        <p className="text-[11px] font-semibold uppercase tracking-[0.16em] text-indigo-500">Batey AI · Revenue workspace</p>
        <h1 className="mt-1 text-lg font-semibold tracking-tight text-slate-900 sm:text-xl">Good to see you, Charvi</h1>
      </div>

      <div className="flex items-center gap-4">
        <div className="hidden items-center gap-2 rounded-xl border border-slate-200/90 bg-slate-50/80 px-3 py-2 text-slate-400 lg:flex">
          <Search className="h-4 w-4 text-slate-500" />
          <span className="text-sm">Search workspace</span>
          <kbd className="ml-8 inline-flex items-center gap-0.5 rounded border border-slate-200 bg-white px-1.5 py-0.5 text-[10px] font-semibold"><Command size={10} />K</kbd>
        </div>

        <button className="focus-ring hidden h-10 items-center gap-2 rounded-xl bg-slate-900 px-3 text-sm font-semibold text-white shadow-sm transition hover:bg-slate-800 xl:inline-flex" aria-label="Create a new lead">
          <Plus size={16} />New lead
        </button>
        <button className="focus-ring hidden size-10 items-center justify-center rounded-xl bg-indigo-50 text-indigo-600 transition hover:bg-indigo-100 sm:inline-flex" aria-label="Open AI assistant">
          <Sparkles className="h-4 w-4" />
        </button>
        <button className="focus-ring relative flex size-10 items-center justify-center rounded-xl border border-slate-200 bg-white text-slate-600 transition hover:border-slate-300 hover:bg-slate-50" aria-label="View notifications">
          <Bell className="h-5 w-5" />
          <span className="absolute right-2 top-2 size-1.5 rounded-full bg-indigo-500 ring-2 ring-white" />
        </button>
        <button className="focus-ring hidden items-center gap-2 rounded-xl border-l border-slate-100 pl-4 text-left lg:flex" aria-label="Open account menu">
          <span className="grid size-9 place-items-center rounded-full bg-gradient-to-br from-indigo-500 to-violet-600 text-xs font-bold text-white">CP</span>
          <span className="hidden xl:block"><span className="block text-sm font-semibold text-slate-800">Charvi Paliwal</span><span className="block text-xs text-slate-500">Administrator</span></span>
          <ChevronDown size={15} className="text-slate-400" />
        </button>
      </div>
    </header>
  );
}
