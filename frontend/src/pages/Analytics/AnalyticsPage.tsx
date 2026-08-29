import { useState } from "react";
import { Activity, BarChart3, CalendarDays, CheckCircle2, Download, RefreshCw, Phone, TimerReset, TrendingUp, Users } from "lucide-react";
import { useDashboardStats, useRecentCalls, useRecentLeads } from "@/hooks/useDashboard";
import PageContainer from "@/components/layout/PageContainer";
import SectionHeader from "@/components/common/SectionHeader";
import StatCard from "@/components/dashboard/cards/StatCard";
import { CallOutcomes, LeadsOverTime, PipelineDistribution, PipelineFunnel, SourceDistribution } from "@/components/analytics/AnalyticsVisuals";
import type { CallRecord, LeadRecord } from "@/types/data";
import { formatCurrency, formatDuration } from "@/lib/formatters";
import { leadScore, normalizedStage } from "@/lib/lead-utils";

type DashboardStats = { total_leads?: number; today_calls?: number; completed_calls?: number; average_duration?: number | string };

export default function AnalyticsPage() {
  const [range, setRange] = useState("7d");
  const { data: statsData, isLoading, refetch: refetchStats, isFetching: fetchingStats } = useDashboardStats();
  const { data: leadsData, refetch: refetchLeads } = useRecentLeads();
  const { data: callsData, refetch: refetchCalls } = useRecentCalls();
  const stats = (statsData ?? {}) as DashboardStats;
  const leads = (Array.isArray(leadsData) ? leadsData : []) as LeadRecord[];
  const calls = (Array.isArray(callsData) ? callsData : []) as CallRecord[];
  const scoreAverage = leads.length ? Math.round(leads.reduce((sum, lead) => sum + leadScore(lead), 0) / leads.length) : 0;
  const qualified = leads.filter((lead) => ["QUALIFIED", "NEGOTIATION", "PROPOSAL_SENT", "CONVERTED"].includes(normalizedStage(lead.status))).length;
  const converted = leads.filter((lead) => normalizedStage(lead.status) === "CONVERTED").length;
  const hot = leads.filter((lead) => leadScore(lead) >= 85).length;
  const active = leads.filter((lead) => !["CONVERTED", "LOST"].includes(normalizedStage(lead.status))).length;
  const pipelineValue = leads.reduce((sum, lead) => { const amount = Number(String(lead.budget ?? "").replace(/[^\d.-]/g, "")); return sum + (Number.isFinite(amount) ? amount : 0); }, 0);
  const refresh = () => { void refetchStats(); void refetchLeads(); void refetchCalls(); };
  const exportReport = () => { const content = [["Metric", "Value"], ["Total leads", String(stats.total_leads ?? leads.length)], ["Active leads", String(active)], ["Qualified leads", String(qualified)], ["Hot leads", String(hot)], ["Converted leads", String(converted)], ["Calls today", String(stats.today_calls ?? 0)], ["Average duration", formatDuration(stats.average_duration)], ["AI opportunity score", String(scoreAverage)], ["Pipeline value", formatCurrency(pipelineValue)]].map((row) => row.join(",")).join("\n"); const href = URL.createObjectURL(new Blob([content], { type: "text/csv" })); const anchor = document.createElement("a"); anchor.href = href; anchor.download = "batey-ai-analytics.csv"; anchor.click(); URL.revokeObjectURL(href); };

  const cards = [
    { title: "Total leads", value: stats.total_leads ?? leads.length, icon: Users }, { title: "Active leads", value: active, icon: Activity },
    { title: "Qualified leads", value: qualified, icon: CheckCircle2 }, { title: "Hot leads", value: hot, icon: TrendingUp },
    { title: "Calls today", value: stats.today_calls ?? 0, icon: Phone }, { title: "Average duration", value: formatDuration(stats.average_duration), icon: TimerReset },
    { title: "AI opportunity score", value: `${scoreAverage}/100`, icon: BarChart3 }, { title: "Revenue pipeline", value: formatCurrency(pipelineValue), icon: CalendarDays },
  ];

  return <PageContainer>
    <SectionHeader title="Analytics command center" subtitle="Live CRM intelligence from your existing lead and conversation data." action={<div className="flex flex-wrap items-center gap-2"><div className="flex rounded-xl border border-slate-200 bg-white p-1">{["7d", "30d", "90d"].map((item) => <button key={item} onClick={() => setRange(item)} className={`focus-ring rounded-lg px-2.5 py-1.5 text-xs font-semibold transition ${range === item ? "bg-indigo-50 text-indigo-700" : "text-slate-500 hover:text-slate-800"}`}>{item}</button>)}</div><button onClick={refresh} className="focus-ring inline-flex h-9 items-center gap-2 rounded-xl border border-slate-200 bg-white px-3 text-sm font-semibold text-slate-700 hover:bg-slate-50"><RefreshCw size={15} className={fetchingStats ? "animate-spin" : ""} />Refresh</button><button onClick={exportReport} className="focus-ring inline-flex h-9 items-center gap-2 rounded-xl bg-indigo-600 px-3 text-sm font-semibold text-white shadow-sm shadow-indigo-600/20 hover:bg-indigo-700"><Download size={15} />Export</button></div>} />
    {isLoading ? <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">{Array.from({ length: 8 }).map((_, index) => <div key={index} className="h-32 animate-pulse rounded-2xl bg-slate-200/70" />)}</div> : <><div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">{cards.map((card) => <StatCard key={card.title} {...card} />)}</div><p className="mt-3 text-xs text-slate-400">Score and pipeline figures are computed from existing CRM fields; no new backend analytics data is required.</p><div className="mt-6 grid gap-5 xl:grid-cols-[minmax(0,1.35fr)_minmax(330px,0.85fr)]"><LeadsOverTime leads={leads} /><PipelineFunnel leads={leads} /></div><div className="mt-5 grid gap-5 xl:grid-cols-3"><SourceDistribution leads={leads} /><CallOutcomes calls={calls} /><PipelineDistribution leads={leads} /></div></>}
  </PageContainer>;
}
