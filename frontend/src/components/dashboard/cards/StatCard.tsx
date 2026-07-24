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
    <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm transition-all duration-300 hover:-translate-y-1 hover:shadow-lg">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-slate-500">{title}</p>

          <h2 className="mt-3 text-3xl font-bold text-slate-900">
            {value}
          </h2>
        </div>

        <div className="flex h-14 w-14 items-center justify-center rounded-2xl bg-blue-50">
          <Icon className="h-7 w-7 text-blue-600" />
        </div>
      </div>

      {trend && (
        <div className="mt-6 flex items-center gap-2">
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