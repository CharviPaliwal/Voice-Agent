import { ArrowUpRight, MoreHorizontal } from "lucide-react";
import type { ReactNode } from "react";
import type { CallRecord, LeadRecord } from "@/types/data";
import { PIPELINE_STAGES, normalizedStage } from "@/lib/lead-utils";

export function ChartCard({ title, subtitle, children, action }: { title: string; subtitle: string; children: ReactNode; action?: ReactNode }) {
  return <section className="app-panel rounded-2xl p-5 sm:p-6"><div className="flex items-start justify-between gap-3"><div><h2 className="text-base font-semibold text-slate-900">{title}</h2><p className="mt-1 text-sm text-slate-500">{subtitle}</p></div>{action ?? <button className="focus-ring inline-flex size-8 items-center justify-center rounded-lg text-slate-400 hover:bg-slate-100" aria-label={`More options for ${title}`}><MoreHorizontal size={18} /></button>}</div>{children}</section>;
}

export function LeadsOverTime({ leads }: { leads: LeadRecord[] }) {
  const days = Array.from({ length: 7 }, (_, index) => { const date = new Date(); date.setDate(date.getDate() - (6 - index)); return date; });
  const values = days.map((date) => leads.filter((lead) => { if (!lead.created_at) return false; const created = new Date(lead.created_at); return created.getFullYear() === date.getFullYear() && created.getMonth() === date.getMonth() && created.getDate() === date.getDate(); }).length);
  const max = Math.max(...values, 1);
  return <ChartCard title="Leads over time" subtitle="New leads captured in the last 7 days" action={<span className="rounded-full bg-emerald-50 px-2.5 py-1 text-xs font-semibold text-emerald-700">Live data</span>}><div className="mt-7 flex h-48 items-end gap-2">{values.map((value, index) => <div key={days[index].toISOString()} className="group relative flex h-full flex-1 flex-col justify-end"><div className="absolute -top-7 left-1/2 hidden -translate-x-1/2 rounded-md bg-slate-900 px-2 py-1 text-xs font-semibold text-white group-hover:block">{value} leads</div><div className="min-h-1 rounded-t-md bg-gradient-to-t from-[#1e5ea8] to-[#73b7ea] transition-all duration-500 group-hover:from-[#174b88] group-hover:to-[#5da7dc]" style={{ height: `${Math.max(4, value / max * 100)}%` }} /><span className="mt-2 text-center text-[10px] font-medium text-slate-400">{days[index].toLocaleDateString("en", { weekday: "narrow" })}</span></div>)}</div><div className="mt-2 flex items-center gap-1 text-xs text-emerald-600"><ArrowUpRight size={14} />Based on lead creation dates available in CRM</div></ChartCard>;
}

export function PipelineFunnel({ leads }: { leads: LeadRecord[] }) {
  const counts = ["NEW", "CONTACTED", "QUALIFIED", "CONVERTED"].map((stage) => ({ stage, count: leads.filter((lead) => normalizedStage(lead.status) === stage).length }));
  const max = Math.max(...counts.map((item) => item.count), 1);
  const labels: Record<string, string> = { NEW: "New", CONTACTED: "Contacted", QUALIFIED: "Qualified", CONVERTED: "Converted" };
  return <ChartCard title="Conversion funnel" subtitle="Progress from new lead to closed outcome"><div className="mt-6 space-y-3">{counts.map((item, index) => <div key={item.stage}><div className="mb-1.5 flex justify-between text-xs"><span className="font-medium text-slate-600">{labels[item.stage]}</span><span className="font-semibold text-slate-800">{item.count}</span></div><div className="h-8 overflow-hidden rounded-lg bg-slate-100"><div className="flex h-full items-center rounded-lg bg-gradient-to-r from-[#1e5ea8] to-[#4d9cd4] px-3 text-xs font-semibold text-white transition-all duration-700" style={{ width: `${Math.max(10, item.count / max * 100)}%`, opacity: 1 - index * 0.12 }}>{item.count ? `${Math.round(item.count / Math.max(leads.length, 1) * 100)}%` : ""}</div></div></div>)}</div></ChartCard>;
}

export function SourceDistribution({ leads }: { leads: LeadRecord[] }) {
  const sourceCounts = leads.reduce<Record<string, number>>((acc, lead) => { const source = lead.source || "Manual"; acc[source] = (acc[source] || 0) + 1; return acc; }, {});
  const entries = Object.entries(sourceCounts).sort((a, b) => b[1] - a[1]).slice(0, 4);
  const total = Math.max(leads.length, 1);
  const colors = ["#6366f1", "#8b5cf6", "#14b8a6", "#f59e0b"];
  const gradients = entries.reduce<{ stops: string[]; previous: number }>((acc, [, count], index) => { const start = acc.previous; const end = start + count / total * 100; return { stops: [...acc.stops, `${colors[index]} ${start}% ${end}%`], previous: end }; }, { stops: [], previous: 0 }).stops.join(", ") || "#e2e8f0 0 100%";
  return <ChartCard title="Lead sources" subtitle="Where your prospects are coming from"><div className="mt-6 flex items-center gap-6"><div className="relative grid size-32 shrink-0 place-items-center rounded-full" style={{ background: `conic-gradient(${gradients})` }}><div className="grid size-20 place-items-center rounded-full bg-white text-center"><span className="text-2xl font-semibold tracking-tight text-slate-900">{leads.length}</span><span className="text-[10px] font-medium uppercase tracking-wider text-slate-400">Leads</span></div></div><div className="min-w-0 flex-1 space-y-2.5">{entries.length ? entries.map(([source, count], index) => <div key={source} className="flex items-center justify-between gap-3 text-sm"><span className="flex min-w-0 items-center gap-2 text-slate-600"><i className="size-2 shrink-0 rounded-full" style={{ background: colors[index] }} /> <span className="truncate">{source}</span></span><span className="font-semibold text-slate-800">{count}</span></div>) : <p className="text-sm text-slate-500">No source data yet.</p>}</div></div></ChartCard>;
}

export function CallOutcomes({ calls }: { calls: CallRecord[] }) {
  const counts = calls.reduce<Record<string, number>>((acc, call) => { const status = call.status || "Unknown"; acc[status] = (acc[status] || 0) + 1; return acc; }, {});
  const entries = Object.entries(counts).slice(0, 4);
  return <ChartCard title="Call outcomes" subtitle="Results from recent AI conversations"><div className="mt-6 space-y-4">{entries.length ? entries.map(([status, count]) => <div key={status}><div className="mb-1.5 flex justify-between text-xs"><span className="font-medium capitalize text-slate-600">{status.replaceAll("_", " ")}</span><span className="font-semibold text-slate-800">{count}</span></div><div className="h-2 overflow-hidden rounded-full bg-slate-100"><div className="h-full rounded-full bg-gradient-to-r from-[#2563eb] to-[#58a6dc] transition-all duration-500" style={{ width: `${count / Math.max(calls.length, 1) * 100}%` }} /></div></div>) : <div className="rounded-xl border border-dashed border-slate-200 bg-slate-50/60 px-4 py-9 text-center text-sm text-slate-500">Call outcomes will appear once conversations are recorded.</div>}</div></ChartCard>;
}

export function PipelineDistribution({ leads }: { leads: LeadRecord[] }) {
  const activeStages = PIPELINE_STAGES.filter((stage) => leads.some((lead) => normalizedStage(lead.status) === stage.key));
  return <ChartCard title="Pipeline distribution" subtitle="Current lead status across your CRM"><div className="mt-5 grid grid-cols-2 gap-2 sm:grid-cols-4">{activeStages.length ? activeStages.slice(0, 4).map((stage) => { const count = leads.filter((lead) => normalizedStage(lead.status) === stage.key).length; return <div key={stage.key} className="rounded-xl bg-slate-50 p-3"><p className="truncate text-xs font-medium text-slate-500">{stage.label}</p><p className="mt-2 text-xl font-semibold tracking-tight text-slate-900">{count}</p></div>; }) : <p className="col-span-4 rounded-xl border border-dashed border-slate-200 py-8 text-center text-sm text-slate-500">No pipeline data yet.</p>}</div></ChartCard>;
}
