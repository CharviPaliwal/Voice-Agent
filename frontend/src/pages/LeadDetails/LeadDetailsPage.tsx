import { useState } from "react";
import type { ReactNode } from "react";
import { ArrowLeft, Building2, CalendarClock, Mail, MapPin, Pencil, Phone, Tag, UserRound } from "lucide-react";
import { useNavigate, useParams } from "react-router-dom";
import { useLead } from "@/hooks/useLead";
import { useUpdateLead } from "@/hooks/useUpdateLead";
import CallPurposeDialog from "@/components/calls/CallPurposeDialog";
import PageContainer from "@/components/layout/PageContainer";
import StatusBadge from "@/components/common/StatusBadge";
import { formatCurrency, initials } from "@/lib/formatters";
import LeadCallReports from "@/components/leads/LeadCallReports";

type EditForm = { name: string; phone: string; email: string; city: string; budget: string; property_type: string; notes: string };

export default function LeadDetailsPage() {
  const navigate = useNavigate();
  const { id } = useParams();
  const { data, isLoading, error } = useLead(id ?? "");
  const updateLead = useUpdateLead(id ?? "");
  const [editing, setEditing] = useState(false);
  const [callStatus, setCallStatus] = useState("");
  const [callDialogOpen, setCallDialogOpen] = useState(false);
  const [editForm, setEditForm] = useState<EditForm | null>(null);

  const openEditor = () => {
    setEditForm({ name: data.name ?? "", phone: data.phone ?? "", email: data.email ?? "", city: data.city ?? "", budget: data.budget ?? "", property_type: data.property_type ?? "", notes: data.notes ?? "" });
    setEditing(true);
  };

  if (isLoading) return <PageContainer><div className="space-y-5"><div className="h-52 animate-pulse rounded-2xl bg-slate-200/70" /><div className="grid gap-4 sm:grid-cols-3">{Array.from({ length: 3 }).map((_, index) => <div key={index} className="h-28 animate-pulse rounded-2xl bg-slate-200/70" />)}</div></div></PageContainer>;
  if (error) return <PageContainer><div className="rounded-2xl border border-rose-200 bg-rose-50 px-5 py-4 font-medium text-rose-700">Failed to load this lead. Please go back and try again.</div></PageContainer>;
  if (!data) return <PageContainer><div className="rounded-2xl border border-slate-200 bg-white px-5 py-10 text-center text-slate-600">Lead not found.</div></PageContainer>;

  const details = [
    { label: "Phone", value: data.phone, icon: Phone }, { label: "Email", value: data.email, icon: Mail },
    { label: "Location", value: data.city, icon: MapPin }, { label: "Property type", value: data.property_type, icon: Building2 },
    { label: "Bedrooms", value: data.bedrooms, icon: Tag }, { label: "Source", value: data.source, icon: CalendarClock },
  ];

  return <PageContainer>
    <button onClick={() => navigate(-1)} className="focus-ring mb-5 inline-flex items-center gap-2 rounded-lg text-sm font-semibold text-slate-500 transition hover:text-slate-900"><ArrowLeft size={16} />Back to leads</button>
    <section className="app-surface overflow-hidden rounded-2xl">
      <div className="relative px-5 py-6 sm:px-7 sm:py-8">
        <div className="absolute right-0 top-0 -z-0 h-48 w-48 -translate-y-1/2 translate-x-1/3 rounded-full bg-indigo-100/70 blur-3xl" />
        <div className="relative z-10 flex flex-col gap-6 lg:flex-row lg:items-center lg:justify-between">
          <div className="flex min-w-0 items-center gap-4"><span className="flex size-14 shrink-0 items-center justify-center rounded-2xl bg-gradient-to-br from-indigo-500 to-violet-600 text-lg font-bold text-white shadow-lg shadow-indigo-500/25">{initials(data.name)}</span><div className="min-w-0"><div className="flex flex-wrap items-center gap-3"><h1 className="truncate text-2xl font-semibold tracking-tight text-slate-950 sm:text-3xl">{data.name}</h1><StatusBadge status={data.status} /></div><p className="mt-2 text-sm text-slate-500">Lead profile · {data.city || "Location pending"}</p></div></div>
          <div className="flex flex-wrap gap-2"><button onClick={openEditor} className="focus-ring inline-flex h-10 items-center gap-2 rounded-xl border border-slate-200 bg-white px-4 text-sm font-semibold text-slate-700 transition hover:border-slate-300 hover:bg-slate-50"><Pencil size={16} />Edit lead</button><button onClick={() => setCallDialogOpen(true)} className="focus-ring inline-flex h-10 items-center gap-2 rounded-xl bg-[#1e3a5f] px-4 text-sm font-semibold text-white shadow-sm shadow-blue-950/20 transition hover:bg-[#163253]"><Phone size={16} />Start call</button></div>
        </div>
        {callStatus && <div className={`relative z-10 mt-6 rounded-xl border px-4 py-3 text-sm font-medium ${callStatus.startsWith("We") ? "border-rose-200 bg-rose-50 text-rose-700" : "border-indigo-100 bg-indigo-50 text-indigo-700"}`}>{callStatus}</div>}
      </div>
    </section>

    <div className="mt-5 grid gap-4 sm:grid-cols-3"><Metric label="Pipeline status" value={<StatusBadge status={data.status} />} /><Metric label="Budget" value={formatCurrency(data.budget)} /><Metric label="Source" value={data.source || "Not captured"} /></div>

    <div className="mt-5 grid gap-5 xl:grid-cols-[minmax(0,1.45fr)_minmax(300px,0.8fr)]">
      <section className="app-panel rounded-2xl p-5 sm:p-6"><h2 className="text-lg font-semibold text-slate-900">Lead details</h2><p className="mt-1 text-sm text-slate-500">Contact information and property preferences.</p><div className="mt-6 grid gap-x-8 gap-y-5 sm:grid-cols-2">{details.map((detail) => { const Icon = detail.icon; return <div key={detail.label} className="flex gap-3"><span className="mt-0.5 flex size-8 shrink-0 items-center justify-center rounded-lg bg-slate-100 text-slate-500"><Icon size={15} /></span><div className="min-w-0"><p className="text-xs font-medium uppercase tracking-wider text-slate-400">{detail.label}</p><p className="mt-1 truncate text-sm font-medium text-slate-700">{detail.value || "Not captured"}</p></div></div>; })}</div></section>
      <section className="app-panel rounded-2xl p-5 sm:p-6"><div className="flex items-center gap-3"><span className="flex size-9 items-center justify-center rounded-xl bg-indigo-50 text-indigo-600"><UserRound size={18} /></span><div><h2 className="font-semibold text-slate-900">AI lead brief</h2><p className="text-xs text-slate-500">Generated from conversations</p></div></div><div className="mt-5 rounded-xl bg-gradient-to-br from-indigo-50 to-violet-50 p-4 text-sm leading-6 text-slate-600">AI-generated insights will appear here as Batey interacts with this lead.</div></section>
    </div>

    <div className="mt-5 grid gap-5 xl:grid-cols-2"><section className="app-panel rounded-2xl p-5 sm:p-6"><h2 className="text-lg font-semibold text-slate-900">Notes</h2><div className="mt-4 rounded-xl bg-slate-50 p-4 text-sm leading-6 text-slate-600">{data.notes || "No notes available for this lead."}</div></section><section className="app-panel rounded-2xl p-5 sm:p-6"><h2 className="text-lg font-semibold text-slate-900">Conversation timeline</h2><div className="mt-4 flex items-center gap-3 rounded-xl border border-dashed border-slate-200 bg-slate-50/60 p-4 text-sm text-slate-500"><span className="flex size-8 items-center justify-center rounded-full bg-white text-indigo-500 shadow-sm"><Phone size={15} /></span>No calls are available yet.</div></section></div>
    <div className="mt-5"><LeadCallReports leadId={id ?? ""} /></div>

    {editing && editForm && <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/30 p-4 backdrop-blur-sm" role="dialog" aria-modal="true" aria-labelledby="edit-lead-title"><div className="w-full max-w-2xl overflow-hidden rounded-2xl bg-white shadow-2xl shadow-slate-950/15"><div className="border-b border-slate-100 px-5 py-5 sm:px-7"><h2 id="edit-lead-title" className="text-xl font-semibold tracking-tight text-slate-900">Edit lead</h2><p className="mt-1 text-sm text-slate-500">Update profile details without affecting the lead workflow.</p></div><div className="grid gap-4 px-5 py-5 sm:grid-cols-2 sm:px-7">{(["name", "phone", "email", "city", "budget", "property_type"] as const).map((field) => <input key={field} value={editForm[field]} onChange={(event) => setEditForm({ ...editForm, [field]: event.target.value })} placeholder={field.replace("_", " ").replace(/\b\w/g, (letter) => letter.toUpperCase())} className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300" />)}</div><textarea value={editForm.notes} onChange={(event) => setEditForm({ ...editForm, notes: event.target.value })} rows={5} placeholder="Notes" className="focus-ring mx-5 mb-5 w-[calc(100%-2.5rem)] rounded-xl border border-slate-200 p-3 text-sm outline-none transition focus:border-indigo-300 sm:mx-7 sm:w-[calc(100%-3.5rem)]" /><div className="flex justify-end gap-3 border-t border-slate-100 px-5 py-4 sm:px-7"><button onClick={() => setEditing(false)} className="focus-ring h-10 rounded-xl border border-slate-200 px-4 text-sm font-semibold text-slate-700 hover:bg-slate-50">Cancel</button><button onClick={async () => { try { await updateLead.mutateAsync(editForm); setEditing(false); alert("✅ Lead updated successfully!"); } catch (err) { console.error(err); alert("❌ Failed to update lead."); } }} disabled={updateLead.isPending} className="focus-ring h-10 rounded-xl bg-indigo-600 px-4 text-sm font-semibold text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-50">{updateLead.isPending ? "Saving…" : "Save changes"}</button></div></div></div>}
    {editing && editForm && <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/30 p-4 backdrop-blur-sm" role="dialog" aria-modal="true" aria-labelledby="edit-lead-title"><div className="w-full max-w-2xl overflow-hidden rounded-2xl bg-white shadow-2xl shadow-slate-950/15"><div className="border-b border-slate-100 px-5 py-5 sm:px-7"><h2 id="edit-lead-title" className="text-xl font-semibold tracking-tight text-slate-900">Edit lead</h2><p className="mt-1 text-sm text-slate-500">Update profile details without affecting the lead workflow.</p></div><div className="grid gap-4 px-5 py-5 sm:grid-cols-2 sm:px-7">{(["name", "phone", "email", "city", "budget", "property_type"] as const).map((field) => <input key={field} value={editForm[field]} onChange={(event) => setEditForm({ ...editForm, [field]: event.target.value })} placeholder={field.replace("_", " ").replace(/\b\w/g, (letter) => letter.toUpperCase())} className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300" />)}</div><textarea value={editForm.notes} onChange={(event) => setEditForm({ ...editForm, notes: event.target.value })} rows={5} placeholder="Notes" className="focus-ring mx-5 mb-5 w-[calc(100%-2.5rem)] rounded-xl border border-slate-200 p-3 text-sm outline-none transition focus:border-indigo-300 sm:mx-7 sm:w-[calc(100%-3.5rem)]" /><div className="flex justify-end gap-3 border-t border-slate-100 px-5 py-4 sm:px-7"><button onClick={() => setEditing(false)} className="focus-ring h-10 rounded-xl border border-slate-200 px-4 text-sm font-semibold text-slate-700 hover:bg-slate-50">Cancel</button><button onClick={async () => { try { await updateLead.mutateAsync(editForm); setEditing(false); alert("✅ Lead updated successfully!"); } catch (err) { console.error(err); alert("❌ Failed to update lead."); } }} disabled={updateLead.isPending} className="focus-ring h-10 rounded-xl bg-indigo-600 px-4 text-sm font-semibold text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-50">{updateLead.isPending ? "Saving…" : "Save changes"}</button></div></div></div>}
    <CallPurposeDialog leadId={id ?? ""} leadName={data.name} open={callDialogOpen} onClose={() => setCallDialogOpen(false)} onStarted={() => setCallStatus("Call started successfully. Batey AI is taking it from here.")} />
  </PageContainer>;
}

function Metric({ label, value }: { label: string; value: ReactNode }) { return <div className="app-panel rounded-2xl p-4"><p className="text-xs font-medium uppercase tracking-wider text-slate-400">{label}</p><div className="mt-2 text-lg font-semibold text-slate-800">{value}</div></div>; }
