import {
  Activity,
  Bot,
  Database,
  Phone,
  Wifi,
} from "lucide-react";
import { useQuery } from "@tanstack/react-query";
import { getUsage } from "@/api/platform";

function Row({
  icon,
  title,
  value,
}: {
  icon: React.ReactNode;
  title: string;
  value: string;
}) {
  return (
    <div className="flex items-center justify-between">
      <div className="flex items-center gap-3">
        {icon}
        <span>{title}</span>
      </div>

      <span className="font-semibold">
        {value}
      </span>
    </div>
  );
}

export default function AIStatusCard() {
  const { data: usage } = useQuery({ queryKey: ["billing-usage"], queryFn: getUsage, retry: false });
  const percentage = Math.min(100, usage?.usage_percentage ?? 0);
  return (
    <div className="app-panel rounded-2xl p-5">
      <div className="mb-6 flex items-center gap-3">
        <div className="flex size-11 items-center justify-center rounded-xl bg-gradient-to-br from-indigo-500 to-violet-600 text-white shadow-md shadow-indigo-500/20"><Bot className="h-5 w-5" /></div>

        <div>
          <h2 className="font-semibold text-slate-900">
            Batey AI
          </h2>

          <p className="mt-0.5 text-xs font-medium text-emerald-600">
            ● Connected & ready
          </p>
        </div>
      </div>

      <div className="space-y-3.5 text-sm text-slate-600">
        <div className="rounded-xl bg-slate-50 p-3"><div className="flex items-center justify-between gap-3"><span className="font-medium">AI usage</span><span className="font-semibold text-slate-800">{usage ? `${Math.round(usage.tokens_used / 1000)}K / ${Math.round(usage.total_token_limit / 1000)}K` : "—"}</span></div><div className="mt-2 h-1.5 overflow-hidden rounded-full bg-slate-200"><div className="h-full rounded-full bg-indigo-600" style={{ width: `${percentage}%` }} /></div><p className="mt-1.5 text-xs text-slate-500">Today: {usage?.today_tokens?.toLocaleString() ?? 0} tokens</p></div>
        <Row
          icon={<Phone className="h-4 w-4 text-indigo-500" />}
          title="Today's Calls"
          value="0"
        />

        <Row
          icon={<Activity className="h-4 w-4 text-indigo-500" />}
          title="Active Calls"
          value="0"
        />

        <Row
          icon={<Database className="h-4 w-4 text-indigo-500" />}
          title="Knowledge Base"
          value="Ready"
        />

        <Row
          icon={<Wifi className="h-4 w-4 text-indigo-500" />}
          title="Latency"
          value="--"
        />
      </div>
    </div>
  );
}
