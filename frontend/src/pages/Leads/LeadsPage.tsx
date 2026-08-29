import { useEffect, useState } from "react";
import { CheckCircle2, XCircle } from "lucide-react";

import LeadsTable from "@/components/leads/LeadsTable";
import LeadToolbar from "@/components/leads/LeadToolbar";
import AddLeadModal from "@/components/leads/AddLeadModal";
import PageContainer from "@/components/layout/PageContainer";
import SectionHeader from "@/components/common/SectionHeader";
import LeadsKanban from "@/components/leads/LeadsKanban";
import LeadDrawer from "@/components/leads/LeadDrawer";
import { useLeads } from "@/hooks/useLeads";
import { useUpdateLeadStage } from "@/hooks/useUpdateLeadStage";
import { normalizedStage } from "@/lib/lead-utils";
import type { LeadRecord } from "@/types/data";

export default function LeadsPage() {
  const [search, setSearch] = useState("");
  const [open, setOpen] = useState(false);
  const [status, setStatus] = useState("all");
  const [view, setView] = useState<"table" | "kanban">("table");
  const [selectedLead, setSelectedLead] = useState<LeadRecord | null>(null);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);
  const { data, isLoading, error } = useLeads();
  const updateStage = useUpdateLeadStage();
  const leads = Array.isArray(data) ? data as LeadRecord[] : [];
  const searchText = search.trim().toLowerCase();
  const visibleLeads = leads.filter((lead) => (status === "all" || normalizedStage(lead.status) === status) && (!searchText || `${lead.name ?? ""} ${lead.phone ?? ""} ${lead.city ?? ""}`.toLowerCase().includes(searchText)));

  useEffect(() => { if (!toast) return; const timeout = window.setTimeout(() => setToast(null), 3600); return () => window.clearTimeout(timeout); }, [toast]);
  const moveLead = (lead: LeadRecord, stage: string) => updateStage.mutate({ id: String(lead.id), status: stage }, { onSuccess: () => setToast({ message: `${lead.name || "Lead"} moved to ${stage.replaceAll("_", " ").toLowerCase()}.`, type: "success" }), onError: () => setToast({ message: "Couldn’t update the pipeline stage. Please try again.", type: "error" }) });

  return (
    <>
      <PageContainer>
        <SectionHeader title="Leads" subtitle="Manage prospects, prioritize follow-ups, and start a conversation with Batey." />

        <LeadToolbar
          search={search}
          setSearch={setSearch}
          onAdd={() => setOpen(true)}
          status={status}
          setStatus={setStatus}
          view={view}
          setView={setView}
        />

        {isLoading ? <div className="app-panel space-y-3 rounded-2xl p-5 sm:p-6">{Array.from({ length: 7 }).map((_, index) => <div key={index} className="h-12 animate-pulse rounded-xl bg-slate-100" />)}</div> : error ? <div className="rounded-2xl border border-rose-200 bg-rose-50 px-5 py-4 text-sm font-medium text-rose-700">Failed to load leads. Please refresh and try again.</div> : view === "table" ? <LeadsTable leads={visibleLeads} onSelect={setSelectedLead} /> : <LeadsKanban leads={visibleLeads} onSelect={setSelectedLead} onMove={moveLead} />}
      </PageContainer>

      <AddLeadModal
        open={open}
        onClose={() => setOpen(false)}
      />
      <LeadDrawer lead={selectedLead} onClose={() => setSelectedLead(null)} />
      {toast && <div className={`fixed bottom-5 right-5 z-[60] flex max-w-sm items-center gap-3 rounded-xl border px-4 py-3 text-sm font-medium shadow-xl ${toast.type === "success" ? "border-emerald-200 bg-white text-emerald-700" : "border-rose-200 bg-white text-rose-700"}`} role="status">{toast.type === "success" ? <CheckCircle2 size={18} /> : <XCircle size={18} />}<span>{toast.message}</span></div>}
    </>
  );
}
