import { Eye, Pencil, Phone, UsersRound } from "lucide-react";
import { useState } from "react";
import StatusBadge from "@/components/common/StatusBadge";
import { formatCurrency, initials } from "@/lib/formatters";
import type { LeadRecord } from "@/types/data";
import CallPurposeDialog from "@/components/calls/CallPurposeDialog";


interface Props {
  leads: LeadRecord[];
  onSelect: (lead: LeadRecord) => void;
}

export default function LeadsTable({ leads, onSelect }: Props) {
  const [callLead, setCallLead] = useState<LeadRecord | null>(null);

  return (
    <div className="app-panel overflow-hidden rounded-2xl">
      <div className="flex items-center justify-between border-b border-slate-100 px-5 py-4 sm:px-6"><div><p className="font-semibold text-slate-900">All leads</p><p className="mt-1 text-sm text-slate-500">{leads.length} {leads.length === 1 ? "result" : "results"}</p></div><span className="hidden rounded-full bg-slate-100 px-2.5 py-1 text-xs font-medium text-slate-500 sm:inline">Updated live</span></div>
      <div className="max-h-[calc(100vh-275px)] overflow-auto"><table className="w-full min-w-[850px]">
        <thead className="bg-slate-50/80">
          <tr className="sticky top-0 z-10 border-b border-slate-100 bg-slate-50/95 text-left text-xs font-semibold uppercase tracking-wider text-slate-500 backdrop-blur">
            <th className="py-3 pl-5 sm:pl-6">Lead</th>
            <th className="py-3">Phone</th>
            <th className="py-3">City</th>
            <th className="py-3">Budget</th>
            <th className="py-3">Status</th>
            <th className="py-3 pr-5 text-right sm:pr-6">Actions</th>
          </tr>
        </thead>

        <tbody>
          {leads.map((lead: LeadRecord) => (
            <tr key={lead.id} className="group border-b border-slate-100 last:border-none transition-colors hover:bg-slate-50/70">
              <td className="py-3.5 pl-5 sm:pl-6"><button onClick={() => onSelect(lead)} className="focus-ring flex items-center gap-3 rounded-lg text-left"><span className="flex size-9 items-center justify-center rounded-full bg-indigo-100 text-xs font-bold text-indigo-700">{initials(lead.name)}</span><span><span className="block font-semibold text-slate-800 group-hover:text-indigo-700">{lead.name || "Unknown lead"}</span><span className="mt-0.5 block text-xs text-slate-500">{lead.email || "No email"}</span></span></button></td>
              <td className="py-3.5 text-sm text-slate-600">{lead.phone || "—"}</td>
              <td className="py-3.5 text-sm text-slate-600">{lead.city || "—"}</td>
              <td className="py-3.5 text-sm font-medium text-slate-700">{formatCurrency(lead.budget)}</td>
              <td className="py-3.5"><StatusBadge status={lead.status} /></td>

              <td className="py-3.5 pr-5 sm:pr-6">
                <div className="flex justify-end gap-1">

                  <button
                    onClick={() => onSelect(lead)}
                    className="focus-ring inline-flex size-8 items-center justify-center rounded-lg text-slate-500 transition hover:bg-white hover:text-indigo-600 hover:shadow-sm"
                    title="View Lead"
                  >
                    <Eye size={18} />
                  </button>

                  <button
                    onClick={() => onSelect(lead)}
                    className="focus-ring inline-flex size-8 items-center justify-center rounded-lg text-slate-500 transition hover:bg-white hover:text-indigo-600 hover:shadow-sm"
                    title="Edit Lead"
                  >
                    <Pencil size={18} />
                  </button>

                  <button
  onClick={() => setCallLead(lead)}
  className="focus-ring inline-flex size-8 items-center justify-center rounded-lg text-slate-500 transition hover:bg-white hover:text-emerald-600 hover:shadow-sm disabled:opacity-50"
  title="Call Lead"
>
  <Phone size={18} />
</button>

                </div>
              </td>
            </tr>
          ))}
          {leads.length === 0 && <tr><td colSpan={6} className="px-5 py-14 text-center"><UsersRound className="mx-auto mb-3 text-slate-300" size={28} /><p className="font-medium text-slate-700">No matching leads</p><p className="mt-1 text-sm text-slate-500">Try a different name, phone number, or stage.</p></td></tr>}
        </tbody>
      </table></div>
      <CallPurposeDialog leadId={String(callLead?.id ?? "")} leadName={callLead?.name} open={!!callLead} onClose={() => setCallLead(null)} />
    </div>
  );
}
