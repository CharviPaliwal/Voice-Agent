import { useEffect, useState } from "react";
import { CalendarClock, CheckCircle2, Clock3, Mail, MapPin, Phone, X } from "lucide-react";
import type { LeadRecord } from "@/types/data";
import { formatCurrency, formatRelativeDateTime, initials } from "@/lib/formatters";
import { leadScore } from "@/lib/lead-utils";
import LeadScore from "./LeadScore";
import StatusBadge from "@/components/common/StatusBadge";
import CallPurposeDialog from "@/components/calls/CallPurposeDialog";

export default function LeadDrawer({ lead, onClose }: { lead: LeadRecord | null; onClose: () => void }) {
  const [scoreOpen, setScoreOpen] = useState(false);
  const [callOpen, setCallOpen] = useState(false);

  useEffect(() => { const closeOnEscape = (event: KeyboardEvent) => { if (event.key === "Escape") onClose(); }; window.addEventListener("keydown", closeOnEscape); return () => window.removeEventListener("keydown", closeOnEscape); }, [onClose]);
  if (!lead) return null;
  const score = leadScore(lead);
  const activities = [
    { icon: CheckCircle2, label: "Lead created", time: formatRelativeDateTime(lead.created_at), tone: "text-emerald-500" },
    { icon: Clock3, label: "Profile last updated", time: formatRelativeDateTime(lead.updated_at), tone: "text-indigo-500" },
    { icon: CalendarClock, label: "Next action", time: lead.status ? `Move through ${lead.status.replaceAll("_", " ").toLowerCase()}` : "Awaiting outreach", tone: "text-amber-500" },
  ];

  return <div className="fixed inset-0 z-50 flex justify-end bg-slate-950/25 backdrop-blur-[2px]" role="dialog" aria-modal="true" aria-labelledby="lead-drawer-title">
    <aside className="flex h-full w-full max-w-xl flex-col bg-white shadow-2xl shadow-slate-950/20 animate-in slide-in-from-right duration-300">
      <header className="border-b border-slate-100 px-5 py-5 sm:px-6"><div className="flex items-start justify-between gap-4"><div className="flex min-w-0 items-center gap-3"><span className="grid size-11 shrink-0 place-items-center rounded-xl bg-gradient-to-br from-blue-600 to-sky-500 text-sm font-bold text-white">{initials(lead.name)}</span><div className="min-w-0"><div className="flex flex-wrap items-center gap-2"><h2 id="lead-drawer-title" className="truncate text-lg font-semibold tracking-tight text-slate-900">{lead.name || "Unknown lead"}</h2><StatusBadge status={lead.status} /></div><p className="mt-1 text-sm text-slate-500">Lead profile</p></div></div><button onClick={onClose} className="focus-ring inline-flex size-9 shrink-0 items-center justify-center rounded-lg text-slate-400 hover:bg-slate-100 hover:text-slate-700" aria-label="Close lead profile"><X size={18} /></button></div><button onClick={() => setCallOpen(true)} className="focus-ring mt-5 inline-flex h-10 w-full items-center justify-center gap-2 rounded-xl bg-[#1e3a5f] text-sm font-semibold text-white shadow-sm shadow-blue-950/20 transition hover:bg-[#163253]"><Phone size={16} />Start AI call</button></header>
      <div className="flex-1 overflow-y-auto px-5 py-5 sm:px-6"><section><h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">Opportunity score</h3><div className="mt-2"><LeadScore score={score} expanded={scoreOpen} onToggle={() => setScoreOpen((value) => !value)} /></div></section><section className="mt-6"><h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">Customer profile</h3><div className="mt-3 grid gap-3 rounded-xl border border-slate-100 p-4 text-sm"><Detail icon={Phone} label="Phone" value={lead.phone} /><Detail icon={Mail} label="Email" value={lead.email} /><Detail icon={MapPin} label="Location" value={lead.city} /><Detail icon={CalendarClock} label="Budget" value={formatCurrency(lead.budget)} /></div></section><section className="mt-6"><h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">AI summary</h3><div className="mt-3 rounded-xl bg-gradient-to-br from-blue-50 to-slate-50 p-4 text-sm leading-6 text-slate-600">{lead.notes || "No AI summary is available yet. Batey will add context as conversations happen."}</div></section><section className="mt-6"><h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">Activity timeline</h3><ol className="mt-4 space-y-4">{activities.map((activity, index) => { const Icon = activity.icon; return <li key={activity.label} className="relative flex gap-3"><span className="relative z-10 grid size-8 shrink-0 place-items-center rounded-full bg-slate-50 ring-4 ring-white"><Icon size={15} className={activity.tone} /></span>{index < activities.length - 1 && <span className="absolute left-4 top-8 h-6 border-l border-dashed border-slate-200" />}<div className="pb-1"><p className="text-sm font-medium text-slate-700">{activity.label}</p><p className="mt-0.5 text-xs text-slate-500">{activity.time}</p></div></li>; })}</ol></section><section className="mt-6"><h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">Conversation history</h3><div className="mt-3 rounded-xl border border-dashed border-slate-200 bg-slate-50/60 p-4 text-sm text-slate-500">No linked recordings or transcripts are available for this lead yet.</div></section></div>
    </aside>
    <CallPurposeDialog leadId={String(lead.id)} leadName={lead.name} open={callOpen} onClose={() => setCallOpen(false)} />
  </div>;
}

function Detail({ icon: Icon, label, value }: { icon: typeof Phone; label: string; value?: string | number | null }) { return <div className="flex items-center gap-3"><Icon size={15} className="text-indigo-500" /><span className="w-20 shrink-0 text-slate-400">{label}</span><span className="truncate font-medium text-slate-700">{value || "Not captured"}</span></div>; }
