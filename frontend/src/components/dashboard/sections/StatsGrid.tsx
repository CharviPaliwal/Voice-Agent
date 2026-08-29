import {
  Users,
  Phone,
  Clock,
  CheckCircle,
} from "lucide-react";

import StatCard from "../cards/StatCard";
import { useDashboardStats } from "@/hooks/useDashboard";

export default function StatsGrid() {
  const { data, isLoading } = useDashboardStats();

  if (isLoading) {
    return (
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
        {Array.from({ length: 4 }).map((_, i) => (
          <div
            key={i}
            className="h-40 animate-pulse rounded-3xl bg-slate-200"
          />
        ))}
      </div>
    );
  }

  return (
    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <StatCard
    title="Total Leads"
    value={data?.total_leads ?? 0}
    icon={Users}
/>

<StatCard
    title="Today's Calls"
    value={data?.today_calls ?? 0}
    icon={Phone}
/>

<StatCard
    title="Completed Calls"
    value={data?.completed_calls ?? 0}
    icon={CheckCircle}
/>

<StatCard
    title="Avg Duration"
    value={`${data?.average_duration ?? 0}s`}
    icon={Clock}
/>
    </div>
  );
}
