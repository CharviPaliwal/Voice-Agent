import { useRecentLeads } from "@/hooks/useRecentLeads";
import { ArrowUpRight, Users } from "lucide-react";
import { Link } from "react-router-dom";
import StatusBadge from "@/components/common/StatusBadge";
import { formatCurrency, initials } from "@/lib/formatters";
import type { LeadRecord } from "@/types/data";

export default function RecentLeadsTable() {
  const { data, isLoading } = useRecentLeads();

  return (
    <div className="app-panel overflow-hidden rounded-2xl">
      <div className="flex items-center justify-between px-5 pb-4 pt-5 sm:px-6">
        <div><h2 className="text-lg font-semibold text-slate-900">Recent leads</h2><p className="mt-1 text-sm text-slate-500">Latest opportunities in your pipeline</p></div>
        <Link to="/leads" className="focus-ring inline-flex items-center gap-1 text-sm font-semibold text-indigo-600 hover:text-indigo-700">View all <ArrowUpRight size={15} /></Link>
      </div>

      {isLoading ? (
        <div className="space-y-3 px-5 pb-5 sm:px-6">{Array.from({ length: 4 }).map((_, index) => <div key={index} className="h-10 animate-pulse rounded-lg bg-slate-100" />)}</div>
      ) : (
        <div className="overflow-x-auto"><table className="w-full min-w-[580px]">
          <thead className="border-y border-slate-100 bg-slate-50/70">
            <tr className="text-left text-xs font-semibold uppercase tracking-wider text-slate-500">
              <th className="py-3 pl-5 sm:pl-6">Lead</th>
              <th className="py-3">City</th>
              <th className="py-3">Budget</th>
              <th className="py-3 pr-5 sm:pr-6">Status</th>
            </tr>
          </thead>

          <tbody>
            {Array.isArray(data) && data.length > 0 ?
              data.map((lead: LeadRecord) => (
              <tr
                key={lead.id}
                className="group border-b border-slate-100 last:border-none transition-colors hover:bg-slate-50/80"
              >
                <td className="py-3.5 pl-5 sm:pl-6"><Link to={`/leads/${lead.id}`} className="flex items-center gap-3 focus-ring"><span className="flex size-8 items-center justify-center rounded-full bg-indigo-100 text-xs font-bold text-indigo-700">{initials(lead.name)}</span><span className="font-medium text-slate-800 group-hover:text-indigo-700">{lead.name}</span></Link>
                </td>

                <td className="text-sm text-slate-600">{lead.city || "—"}</td>

                <td className="text-sm font-medium text-slate-700">{formatCurrency(lead.budget)}</td>

                <td className="pr-5 sm:pr-6"><StatusBadge status={lead.status} /></td>
              </tr>
            )) : <tr><td colSpan={4} className="px-5 py-10 text-center text-sm text-slate-500 sm:px-6"><Users className="mx-auto mb-2 text-slate-300" size={22} />No recent leads yet.</td></tr>}
          </tbody>
        </table></div>
      )}
    </div>
  );
}
