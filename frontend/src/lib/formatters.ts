export function initials(name?: string) {
  return (name ?? "Unknown")
    .split(" ")
    .filter(Boolean)
    .slice(0, 2)
    .map((part) => part[0])
    .join("")
    .toUpperCase();
}

export function formatDuration(seconds?: number | string | null) {
  const total = Number(seconds) || 0;
  const minutes = Math.floor(total / 60);
  const remainder = Math.floor(total % 60);
  return minutes ? `${minutes}m ${remainder.toString().padStart(2, "0")}s` : `${remainder}s`;
}

export function formatCurrency(value?: number | string | null) {
  if (value === undefined || value === null || value === "") return "—";
  const amount = Number(String(value).replace(/[^\d.-]/g, ""));
  if (Number.isNaN(amount)) return String(value);
  return new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 }).format(amount);
}

export function formatDateTime(value?: string | null) {
  const date = parseApiDate(value);
  if (Number.isNaN(date.getTime())) return "—";
  const datePart = new Intl.DateTimeFormat("en-IN", { timeZone: "Asia/Kolkata", day: "2-digit", month: "short", year: "numeric" }).format(date);
  const timePart = new Intl.DateTimeFormat("en-IN", { timeZone: "Asia/Kolkata", hour: "numeric", minute: "2-digit", hour12: true }).format(date);
  return `${datePart} • ${timePart} IST`;
}

export function formatRelativeDateTime(value?: string | null) {
  const date = parseApiDate(value);
  if (Number.isNaN(date.getTime())) return "—";
  const zone = "Asia/Kolkata";
  const dateKey = new Intl.DateTimeFormat("en-CA", { timeZone: zone }).format(date);
  const today = new Intl.DateTimeFormat("en-CA", { timeZone: zone }).format(new Date());
  const yesterdayDate = new Date();
  yesterdayDate.setDate(yesterdayDate.getDate() - 1);
  const yesterday = new Intl.DateTimeFormat("en-CA", { timeZone: zone }).format(yesterdayDate);
  const time = new Intl.DateTimeFormat("en-IN", { timeZone: zone, hour: "numeric", minute: "2-digit", hour12: true }).format(date);
  if (dateKey === today) return `Today • ${time} IST`;
  if (dateKey === yesterday) return `Yesterday • ${time} IST`;
  return formatDateTime(value);
}

function parseApiDate(value?: string | null) {
  if (!value) return new Date(NaN);
  const hasOffset = /(?:Z|[+-]\d{2}:?\d{2})$/i.test(value);
  return new Date(hasOffset ? value : `${value}Z`);
}
