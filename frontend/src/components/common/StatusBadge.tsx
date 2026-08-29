import { cn } from "@/lib/utils";

type Tone = "success" | "warning" | "danger" | "info" | "neutral";

const statusTone = (status?: string): Tone => {
  const value = status?.toLowerCase() ?? "";

  if (["completed", "closed", "qualified", "active", "connected", "success"].some((item) => value.includes(item))) return "success";
  if (["failed", "cancelled", "rejected", "error"].some((item) => value.includes(item))) return "danger";
  if (["pending", "new", "contacted", "in progress", "scheduled"].some((item) => value.includes(item))) return "warning";
  if (["open", "lead", "prospect"].some((item) => value.includes(item))) return "info";
  return "neutral";
};

const toneClasses: Record<Tone, string> = {
  success: "bg-emerald-50 text-emerald-700 ring-emerald-600/15",
  warning: "bg-amber-50 text-amber-700 ring-amber-600/15",
  danger: "bg-rose-50 text-rose-700 ring-rose-600/15",
  info: "bg-indigo-50 text-indigo-700 ring-indigo-600/15",
  neutral: "bg-slate-100 text-slate-600 ring-slate-500/10",
};

function formatStatus(status?: string) {
  if (!status) return "Unknown";
  return status.replaceAll("_", " ").replace(/\b\w/g, (letter) => letter.toUpperCase());
}

export default function StatusBadge({ status, className }: { status?: string; className?: string }) {
  return (
    <span className={cn("inline-flex items-center gap-1.5 rounded-full px-2.5 py-1 text-xs font-semibold ring-1 ring-inset", toneClasses[statusTone(status)], className)}>
      <span className="size-1.5 rounded-full bg-current opacity-75" aria-hidden="true" />
      {formatStatus(status)}
    </span>
  );
}
