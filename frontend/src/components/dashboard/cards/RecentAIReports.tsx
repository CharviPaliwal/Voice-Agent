import { FileText, Sparkles } from "lucide-react";
import { useRecentCallReports } from "@/hooks/useCallReports";
import type { CallReportRecord } from "@/types/data";
import { formatRelativeDateTime } from "@/lib/formatters";

export default function RecentAIReports({ onOpen }: { onOpen: (callSessionId: string) => void }) {
  const { data, isLoading } = useRecentCallReports();
  const reports = (Array.isArray(data) ? data : []) as CallReportRecord[];
  return <section className="app-panel rounded-2xl p-5 sm:p-6"><div className="flex items-center gap-3"><span className="grid size-9 place-items-center rounded-xl bg-blue-50 text-blue-700"><Sparkles size={17} /></span><div><h2 className="font-semibold text-slate-900">Recent AI reports</h2><p className="text-xs text-slate-500">Post-call intelligence from Batey</p></div></div>{isLoading ? <div className="mt-5 space-y-3">{Array.from({ length: 3 }).map((_, index) => <div key={index} className="h-12 animate-pulse rounded-lg bg-slate-100" />)}</div> : <div className="mt-5 divide-y divide-slate-100">{reports.length ? reports.slice(0, 4).map((report) => <button key={report.id} onClick={() => onOpen(report.call_session_id)} className="focus-ring flex w-full items-center gap-3 py-3 text-left first:pt-0 last:pb-0"><span className={`grid size-8 place-items-center rounded-lg ${report.report_status === "completed" ? "bg-emerald-50 text-emerald-600" : report.report_status === "failed" ? "bg-rose-50 text-rose-600" : "bg-amber-50 text-amber-600"}`}><FileText size={15} /></span><span className="min-w-0 flex-1"><span className="block truncate text-sm font-semibold text-slate-800">{report.lead_name || "Call report"}</span><span className="mt-0.5 block truncate text-xs text-slate-500">{report.executive_summary || `${report.report_status} · ${formatRelativeDateTime(report.call_started_at)}`}</span></span></button>) : <p className="py-7 text-center text-sm text-slate-500">Completed calls will generate reports here.</p>}</div>}</section>;
}
