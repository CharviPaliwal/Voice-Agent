import { useState } from "react";
import { ChevronDown, Clock3, FileText, MapPin, Phone, PhoneCall, UserRound } from "lucide-react";
import { useCallHistory } from "@/hooks/useCallHistory";
import PageContainer from "@/components/layout/PageContainer";
import SectionHeader from "@/components/common/SectionHeader";
import EmptyState from "@/components/common/EmptyState";
import StatusBadge from "@/components/common/StatusBadge";
import { formatDuration, formatRelativeDateTime, initials } from "@/lib/formatters";
import type { CallRecord } from "@/types/data";
import CallReportDrawer from "@/components/calls/CallReportDrawer";

export default function CallsPage() {
  const { data, isLoading, error } = useCallHistory();
  const [expandedCall, setExpandedCall] = useState<string | null>(null);
  const [reportCall, setReportCall] = useState<string | null>(null);
  const calls = Array.isArray(data) ? data : [];

  return (
    <PageContainer>
      <SectionHeader title="Call history" subtitle="Review every AI conversation and the context captured from each interaction." />

      {isLoading && <div className="space-y-3">{Array.from({ length: 5 }).map((_, index) => <div key={index} className="app-panel h-28 animate-pulse rounded-2xl" />)}</div>}

      {error && <div className="rounded-2xl border border-rose-200 bg-rose-50 px-5 py-4 text-sm font-medium text-rose-700">Failed to load call history. Please refresh and try again.</div>}

      {!isLoading && !error && calls.length === 0 && <EmptyState icon={PhoneCall} title="No call history yet" description="Once Batey starts calling leads, conversations and AI summaries will appear here." />}

      {!isLoading && !error && calls.length > 0 && <div className="app-panel overflow-hidden rounded-2xl">
        <div className="hidden grid-cols-[minmax(230px,1.4fr)_minmax(155px,0.8fr)_120px_145px_40px] gap-4 border-b border-slate-100 bg-slate-50/80 px-6 py-3 text-xs font-semibold uppercase tracking-wider text-slate-500 lg:grid">
          <span>Contact</span><span>Outcome</span><span>Duration</span><span>Started</span><span />
        </div>
        <div>
          {calls.map((call: CallRecord) => {
            const callId = String(call.call_id ?? call.id);
            const expanded = expandedCall === callId;
            return <article key={callId} className="border-b border-slate-100 last:border-none">
              <div className="grid gap-4 px-5 py-5 lg:grid-cols-[minmax(230px,1.4fr)_minmax(155px,0.8fr)_120px_145px_40px] lg:items-center lg:gap-4 lg:px-6">
                <div className="flex min-w-0 items-center gap-3">
                  <span className="flex size-10 shrink-0 items-center justify-center rounded-full bg-gradient-to-br from-indigo-100 to-violet-100 text-xs font-bold text-indigo-700">{initials(call.lead_name ?? call.name)}</span>
                  <div className="min-w-0"><p className="truncate font-semibold text-slate-800">{call.lead_name ?? call.name ?? "Unknown contact"}</p><p className="mt-0.5 flex items-center gap-1 truncate text-sm text-slate-500"><Phone size={13} />{call.phone || "No phone"}</p></div>
                </div>
                <div><span className="mb-1 block text-xs font-medium text-slate-400 lg:hidden">Outcome</span><StatusBadge status={call.status} /></div>
                <div className="text-sm font-medium text-slate-700"><span className="mb-1 flex items-center gap-1 text-xs font-medium text-slate-400 lg:hidden"><Clock3 size={12} />Duration</span>{formatDuration(call.duration)}</div>
                <div className="text-sm text-slate-600"><span className="mb-1 block text-xs font-medium text-slate-400 lg:hidden">Started</span>{formatRelativeDateTime(call.started_at)}</div>
                <button onClick={() => setExpandedCall(expanded ? null : callId)} className="focus-ring inline-flex size-9 items-center justify-center self-end rounded-lg text-slate-500 transition hover:bg-slate-100 hover:text-indigo-600 lg:self-auto" aria-label={expanded ? "Hide call details" : "Show call details"} aria-expanded={expanded}><ChevronDown size={18} className={`transition-transform ${expanded ? "rotate-180" : ""}`} /></button>
              </div>
              {expanded && <div className="mx-5 mb-5 grid gap-4 rounded-xl border border-slate-100 bg-slate-50/70 p-4 lg:mx-6 lg:grid-cols-[180px_1fr]">
                <div className="space-y-3 text-sm"><div className="flex gap-2 text-slate-600"><UserRound size={16} className="mt-0.5 text-indigo-500" /><div><p className="text-xs font-medium text-slate-400">Contact</p><p className="mt-0.5 font-medium text-slate-700">{call.lead_name ?? call.name ?? "Unknown contact"}</p></div></div><div className="flex gap-2 text-slate-600"><MapPin size={16} className="mt-0.5 text-indigo-500" /><div><p className="text-xs font-medium text-slate-400">Location</p><p className="mt-0.5 font-medium text-slate-700">{call.city || "Not captured"}</p></div></div></div>
                <div><p className="text-xs font-semibold uppercase tracking-wider text-slate-400">AI summary</p><p className="mt-2 text-sm leading-6 text-slate-600">{call.summary || "No summary is available for this conversation."}</p><button onClick={() => setReportCall(callId)} className="focus-ring mt-4 inline-flex h-9 items-center gap-2 rounded-xl border border-blue-200 bg-white px-3 text-sm font-semibold text-blue-700 transition hover:bg-blue-50"><FileText size={15} />View AI call report</button></div>
              </div>}
            </article>;
          })}
        </div>
      </div>}
      <CallReportDrawer callSessionId={reportCall} onClose={() => setReportCall(null)} />
    </PageContainer>
  );
}
