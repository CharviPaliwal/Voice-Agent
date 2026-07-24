import {
  Phone,
  Users,
  CheckCircle,
  Clock,
} from "lucide-react";

import {
  useDashboardStats,
  useRecentCalls,
  useRecentLeads,
} from "@/hooks/useDashboard";

export default function AnalyticsPage() {
  const { data: stats, isLoading } = useDashboardStats();
  const { data: leads } = useRecentLeads();
  const { data: calls } = useRecentCalls();

  if (isLoading) {
    return <div className="p-8">Loading analytics...</div>;
  }

  const cards = [
    {
      title: "Total Leads",
      value: stats?.total_leads ?? 0,
      icon: Users,
    },
    {
      title: "Today's Calls",
      value: stats?.today_calls ?? 0,
      icon: Phone,
    },
    {
      title: "Completed Calls",
      value: stats?.completed_calls ?? 0,
      icon: CheckCircle,
    },
    {
      title: "Avg Duration",
      value: `${stats?.average_duration ?? 0}s`,
      icon: Clock,
    },
  ];

  return (
    <div className="space-y-8 p-8">

      <div>
        <h1 className="text-3xl font-bold">
          Analytics
        </h1>

        <p className="text-slate-500 mt-2">
          AI calling performance overview
        </p>
      </div>

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

        {cards.map((card) => (
          <div
            key={card.title}
            className="rounded-xl border bg-white p-6 shadow-sm"
          >
            <div className="flex items-center justify-between">

              <div>

                <p className="text-sm text-slate-500">
                  {card.title}
                </p>

                <h2 className="mt-2 text-3xl font-bold">
                  {card.value}
                </h2>

              </div>

              <card.icon className="text-blue-600" size={28} />

            </div>
          </div>
        ))}

      </div>

      <div className="grid gap-6 lg:grid-cols-2">

        <div className="rounded-xl border bg-white p-6 shadow-sm">

          <h2 className="mb-5 text-xl font-semibold">
            Recent Leads
          </h2>

          <div className="space-y-4">

            {leads?.slice(0,5).map((lead:any)=>(
              <div
                key={lead.id}
                className="flex items-center justify-between border-b pb-3"
              >
                <div>

                  <p className="font-medium">
                    {lead.name}
                  </p>

                  <p className="text-sm text-slate-500">
                    {lead.phone}
                  </p>

                </div>

                <span className="rounded bg-slate-100 px-3 py-1 text-sm">
                  {lead.status}
                </span>

              </div>
            ))}

          </div>

        </div>

        <div className="rounded-xl border bg-white p-6 shadow-sm">

          <h2 className="mb-5 text-xl font-semibold">
            Recent Calls
          </h2>

          <div className="space-y-4">

            {calls?.slice(0,5).map((call:any)=>(
              <div
                key={call.call_id}
                className="flex items-center justify-between border-b pb-3"
              >
                <div>

                  <p className="font-medium">
                    {call.name}
                  </p>

                  <p className="text-sm text-slate-500">
                    {call.phone}
                  </p>

                </div>

                <span className="rounded bg-blue-100 px-3 py-1 text-sm text-blue-700">
                  {call.status}
                </span>

              </div>
            ))}

          </div>

        </div>

      </div>

    </div>
  );
}