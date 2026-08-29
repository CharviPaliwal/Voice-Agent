import { useState } from "react";
import { FileText, Sparkles } from "lucide-react";
import { useLeadCallReports } from "@/hooks/useCallReports";
import type { CallReportRecord } from "@/types/data";
import { formatRelativeDateTime } from "@/lib/formatters";
import CallReportDrawer from "@/components/calls/CallReportDrawer";

export default function LeadCallReports({ leadId }: { leadId: string }) {
  const { data, isLoading } = useLeadCallReports(leadId);
  const [selected, setSelected] = useState<string | null>(null);
  const reports = (Array.isArray(data) ? data : []) as CallReportRecord[];
  return <><section className="app-panel rounded-2xl p-5 sm:p-6"><div className="flex items-center gap-3"><span className="grid size-9 place-items-center rounded-xl bg-blue-50 text-blue-700"><Sparkles size={17} /></span><div><h2 className="font-semibold text-slate-900">Call intelligence</h2><p className="text-xs text-slate-500">Summaries, requirements, and transcript reviews.</p></div></div>{isLoading ? <div className="mt-5 h-20 animate-pulse rounded-xl bg-slate-100" /> : <div className="mt-5 divide-y divide-slate-100">{reports.length ? reports.map((report) => <button key={report.id} onClick={() => setSelected(report.call_session_id)} className="focus-ring flex w-full items-center gap-3 py-3 text-left first:pt-0 last:pb-0"><span className="grid size-8 place-items-center rounded-lg bg-slate-100 text-slate-600"><FileText size={15} /></span><span className="min-w-0 flex-1"><span className="block truncate text-sm font-semibold text-slate-800">{report.executive_summary || "Call report"}</span><span className="mt-0.5 block text-xs text-slate-500">{formatRelativeDateTime(report.call_started_at)} · {report.report_status}</span></span></button>) : <div className="rounded-xl border border-dashed border-slate-200 bg-slate-50/60 p-4 text-sm text-slate-500">Call reports will appear after Batey completes a conversation with this lead.</div>}</div>}</section><CallReportDrawer callSessionId={selected} onClose={() => setSelected(null)} /></>;
}
