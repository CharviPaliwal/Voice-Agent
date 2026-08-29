import { Columns3, KanbanSquare, ListFilter, Plus, Search, Table2 } from "lucide-react";
import { PIPELINE_STAGES } from "@/lib/lead-utils";

interface Props {
  search: string;
  setSearch: (value: string) => void;
  onAdd: () => void;
  status: string;
  setStatus: (value: string) => void;
  view: "table" | "kanban";
  setView: (view: "table" | "kanban") => void;
}

export default function LeadToolbar({
  search,
  setSearch,
  onAdd,
  status,
  setStatus,
  view,
  setView,
}: Props) {
  return (
    <div className="app-surface mb-5 flex flex-col gap-3 rounded-2xl p-3">
      <div className="flex flex-col gap-3 lg:flex-row lg:items-center lg:justify-between">

      <div className="flex flex-1 flex-col gap-3 sm:flex-row">
      <div className="relative w-full sm:max-w-sm">
        <Search
          className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400"
          size={17}
        />

        <input
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Search leads..."
          className="focus-ring h-10 w-full rounded-xl border border-slate-200 bg-white py-2 pl-10 pr-4 text-sm text-slate-800 placeholder:text-slate-400 transition focus:border-indigo-300"
        />
      </div>
      <div className="relative">
        <ListFilter className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" size={16} />
        <select value={status} onChange={(event) => setStatus(event.target.value)} className="focus-ring h-10 w-full appearance-none rounded-xl border border-slate-200 bg-white py-2 pl-9 pr-8 text-sm font-medium text-slate-600 outline-none transition focus:border-indigo-300 sm:w-48">
          <option value="all">All stages</option>
          {PIPELINE_STAGES.map((stage) => <option key={stage.key} value={stage.key}>{stage.label}</option>)}
        </select>
      </div>
      </div>

      <div className="flex items-center gap-2">
        <div className="flex rounded-xl border border-slate-200 bg-white p-1" role="group" aria-label="Lead view">
          <button onClick={() => setView("table")} className={`focus-ring inline-flex h-8 items-center gap-1.5 rounded-lg px-2.5 text-xs font-semibold transition ${view === "table" ? "bg-indigo-50 text-indigo-700" : "text-slate-500 hover:text-slate-800"}`} aria-pressed={view === "table"}><Table2 size={14} />Table</button>
          <button onClick={() => setView("kanban")} className={`focus-ring inline-flex h-8 items-center gap-1.5 rounded-lg px-2.5 text-xs font-semibold transition ${view === "kanban" ? "bg-indigo-50 text-indigo-700" : "text-slate-500 hover:text-slate-800"}`} aria-pressed={view === "kanban"}><KanbanSquare size={14} />Pipeline</button>
        </div>
      <button
        onClick={onAdd}
        className="focus-ring inline-flex h-10 shrink-0 items-center justify-center gap-2 rounded-xl bg-indigo-600 px-4 text-sm font-semibold text-white shadow-sm shadow-indigo-600/20 transition hover:bg-indigo-700"
      >
        <Plus size={18} />
        Add Lead
      </button>
      </div>
      </div>
      <div className="flex items-center gap-2 border-t border-slate-100 px-1 pt-3 text-xs text-slate-500"><Columns3 size={14} className="text-indigo-500" /><span>Search, filter, and switch views without changing your CRM data.</span></div>

    </div>
  );
}
