import { useRecentLeads } from "@/hooks/useDashboard";

export default function LeadPipelineChart() {
  const { data: leads = [], isLoading } = useRecentLeads();

  if (isLoading) {
    return (
      <div className="rounded-3xl border bg-white p-6 shadow-sm">
        <h2 className="text-2xl font-bold">Lead Pipeline</h2>

        <div className="mt-8 animate-pulse rounded-2xl bg-slate-100 h-72" />
      </div>
    );
  }

  const counts = leads.reduce(
    (acc: Record<string, number>, lead: any) => {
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
    <div className="rounded-3xl border bg-white p-6 shadow-sm">
      <h2 className="text-2xl font-bold">
        Lead Pipeline
      </h2>

      <p className="mt-1 text-sm text-slate-500">
        Distribution of leads by current stage.
      </p>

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

              <div className="h-3 overflow-hidden rounded-full bg-slate-200">
                <div
                  className={`${stage.color} h-full rounded-full transition-all duration-500`}
                  style={{ width: `${percentage}%` }}
                />
              </div>
            </div>
          );
        })}
      </div>

      <div className="mt-8 rounded-2xl bg-slate-50 p-4 text-center">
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