import { useRecentLeads } from "@/hooks/useDashboard";
import type { LeadRecord } from "@/types/data";

export default function LeadPipelineChart() {
  const { data: leads = [], isLoading } = useRecentLeads();

  if (isLoading) {
    return (
      <div className="app-panel rounded-2xl p-5 sm:p-6">
        <h2 className="text-lg font-semibold">Lead pipeline</h2>

        <div className="mt-8 h-72 animate-pulse rounded-xl bg-slate-100" />
      </div>
    );
  }

  const counts = leads.reduce(
    (acc: Record<string, number>, lead: LeadRecord) => {
      const status = lead.status ?? "NEW";
      acc[status] = (acc[status] || 0) + 1;
      return acc;
    },
    {}
  );

  const total = leads.length || 1;

  const stages = [
    {
      label: "New",
      key: "NEW",
      color: "bg-blue-500",
    },
    {
      label: "Contacted",
      key: "CONTACTED",
      color: "bg-yellow-500",
    },
    {
      label: "Qualified",
      key: "QUALIFIED",
      color: "bg-purple-500",
    },
    {
      label: "Closed",
      key: "CLOSED",
      color: "bg-green-500",
    },
  ];

  return (
    <div className="app-panel rounded-2xl p-5 sm:p-6">
      <div className="flex items-start justify-between gap-4"><div><h2 className="text-lg font-semibold text-slate-900">Lead pipeline</h2>

      <p className="mt-1 text-sm text-slate-500">
        Distribution of leads by current stage.
      </p></div><span className="rounded-full bg-indigo-50 px-2.5 py-1 text-xs font-semibold text-indigo-700">Live</span></div>

      <div className="mt-8 space-y-6">
        {stages.map((stage) => {
          const value = counts[stage.key] ?? 0;
          const percentage = (value / total) * 100;

          return (
            <div key={stage.key}>
              <div className="mb-2 flex items-center justify-between">
                <span className="font-medium">
                  {stage.label}
                </span>

                <span className="text-sm text-slate-500">
                  {value}
                </span>
              </div>

              <div className="h-2.5 overflow-hidden rounded-full bg-slate-100">
                <div
                  className={`${stage.color} h-full rounded-full transition-all duration-500`}
                  style={{ width: `${percentage}%` }}
                />
              </div>
            </div>
          );
        })}
      </div>

      <div className="mt-7 rounded-xl bg-slate-50 p-4 text-center">
        <p className="text-sm text-slate-500">
          Total Leads
        </p>

        <p className="mt-1 text-3xl font-bold">
          {leads.length}
        </p>
      </div>
    </div>
  );
}
