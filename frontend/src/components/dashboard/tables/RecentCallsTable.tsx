import { useRecentCalls } from "@/hooks/useRecentCalls";
import { ArrowUpRight, PhoneCall } from "lucide-react";
import { Link } from "react-router-dom";
import StatusBadge from "@/components/common/StatusBadge";
import { formatDuration, initials } from "@/lib/formatters";
import type { CallRecord } from "@/types/data";

export default function RecentCallsTable() {
  const { data, isLoading, error } = useRecentCalls();

  const calls = Array.isArray(data) ? data : [];

  if (isLoading) {
    return (
      <div className="app-panel rounded-2xl p-5 sm:p-6">
        <h2 className="text-lg font-semibold">Recent calls</h2>
        <div className="mt-5 space-y-3">{Array.from({ length: 4 }).map((_, index) => <div key={index} className="h-10 animate-pulse rounded-lg bg-slate-100" />)}</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="rounded-2xl border border-rose-200 bg-rose-50/30 p-5 sm:p-6">
        <h2 className="text-lg font-semibold">Recent calls</h2>
        <p className="mt-3 text-sm text-rose-600">
          Failed to load recent calls.
        </p>
      </div>
    );
  }

  return (
    <div className="app-panel overflow-hidden rounded-2xl">
      <div className="flex items-center justify-between px-5 pb-4 pt-5 sm:px-6">
        <div><h2 className="text-lg font-semibold text-slate-900">Recent calls</h2><p className="mt-1 text-sm text-slate-500">The latest conversations handled by Batey</p></div>
        <Link to="/calls" className="focus-ring inline-flex items-center gap-1 text-sm font-semibold text-indigo-600 hover:text-indigo-700">View all <ArrowUpRight size={15} /></Link>
      </div>

      <div className="overflow-x-auto"><table className="w-full min-w-[500px]">
        <thead className="border-y border-slate-100 bg-slate-50/70">
          <tr className="text-left text-xs font-semibold uppercase tracking-wider text-slate-500">
            <th className="py-3 pl-5 sm:pl-6">Contact</th>
            <th className="py-3">Status</th>
            <th className="py-3 pr-5 sm:pr-6">Duration</th>
          </tr>
        </thead>

        <tbody>
          {calls.length === 0 ? (
            <tr>
              <td
                colSpan={3}
                className="px-5 py-10 text-center text-sm text-slate-500"
              >
                <PhoneCall className="mx-auto mb-2 text-slate-300" size={22} />No recent calls found.
              </td>
            </tr>
          ) : (
            calls.map((call: CallRecord) => (
              <tr
                key={call.call_id}
                className="border-b border-slate-100 last:border-none transition-colors hover:bg-slate-50/80"
              >
                <td className="py-3.5 pl-5 sm:pl-6"><div className="flex items-center gap-3"><span className="flex size-8 items-center justify-center rounded-full bg-violet-100 text-xs font-bold text-violet-700">{initials(call.name ?? call.lead_name)}</span><span className="font-medium text-slate-800">{call.name ?? call.lead_name ?? "Unknown contact"}</span></div>
                </td>

                <td><StatusBadge status={call.status} /></td>

                <td className="pr-5 text-sm font-medium text-slate-700 sm:pr-6">{formatDuration(call.duration)}</td>
              </tr>
            ))
          )}
        </tbody>
      </table></div>
    </div>
  );
}
