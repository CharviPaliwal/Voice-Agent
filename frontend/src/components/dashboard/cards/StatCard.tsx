import { TrendingUp } from "lucide-react";
import type { LucideIcon } from "lucide-react";

interface StatCardProps {
  title: string;
  value: string | number;
  icon: LucideIcon;
  trend?: string;
  trendLabel?: string;
}

export default function StatCard({
  title,
  value,
  icon: Icon,
  trend,
  trendLabel,
}: StatCardProps) {
  return (
    <div className="app-panel group rounded-2xl p-5 transition-all duration-300 hover:-translate-y-0.5 hover:border-indigo-100 hover:shadow-lg hover:shadow-indigo-950/[0.05]">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-medium text-slate-500">{title}</p>

          <h2 className="mt-2 text-3xl font-semibold tracking-tight text-slate-950">
            {value}
          </h2>
        </div>

        <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-indigo-50 transition-transform duration-300 group-hover:scale-105">
          <Icon className="h-5 w-5 text-indigo-600" />
        </div>
      </div>

      {trend && (
        <div className="mt-5 flex items-center gap-2">
          <TrendingUp className="h-4 w-4 text-green-600" />

          <span className="font-medium text-green-600">
            {trend}
          </span>

          <span className="text-sm text-slate-500">
            {trendLabel}
          </span>
        </div>
      )}
    </div>
  );
}
