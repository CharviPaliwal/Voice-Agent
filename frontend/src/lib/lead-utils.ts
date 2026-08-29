import type { LeadRecord } from "@/types/data";

export const PIPELINE_STAGES = [
  { key: "NEW", label: "New lead", icon: "✦", accent: "border-sky-200 bg-sky-50 text-sky-700" },
  { key: "CONTACTED", label: "Contacted", icon: "☎", accent: "border-indigo-200 bg-indigo-50 text-indigo-700" },
  { key: "FOLLOW_UP", label: "Follow-up", icon: "◷", accent: "border-amber-200 bg-amber-50 text-amber-700" },
  { key: "QUALIFIED", label: "Qualified", icon: "✓", accent: "border-violet-200 bg-violet-50 text-violet-700" },
  { key: "NEGOTIATION", label: "Negotiation", icon: "↔", accent: "border-orange-200 bg-orange-50 text-orange-700" },
  { key: "PROPOSAL_SENT", label: "Proposal sent", icon: "◫", accent: "border-fuchsia-200 bg-fuchsia-50 text-fuchsia-700" },
  { key: "CONVERTED", label: "Converted", icon: "✓", accent: "border-emerald-200 bg-emerald-50 text-emerald-700" },
  { key: "LOST", label: "Lost", icon: "×", accent: "border-rose-200 bg-rose-50 text-rose-700" },
] as const;

export function normalizedStage(status?: string) {
  const value = (status ?? "NEW").toUpperCase().replaceAll(" ", "_");
  if (value === "CLOSED") return "CONVERTED";
  if (value === "SCHEDULED") return "FOLLOW_UP";
  return PIPELINE_STAGES.some((stage) => stage.key === value) ? value : "NEW";
}

export function leadScore(lead: LeadRecord) {
  const stage = normalizedStage(lead.status);
  const base = { NEW: 36, CONTACTED: 52, FOLLOW_UP: 61, QUALIFIED: 78, NEGOTIATION: 86, PROPOSAL_SENT: 91, CONVERTED: 100, LOST: 18 }[stage] ?? 36;
  const completeness = [lead.email, lead.city, lead.budget, lead.property_type, lead.notes].filter(Boolean).length * 2;
  return Math.min(100, base + completeness);
}

export function leadScoreLabel(score: number) {
  if (score >= 90) return "Hot lead";
  if (score >= 75) return "Very high";
  if (score >= 55) return "Engaged";
  if (score >= 35) return "Nurture";
  return "Low priority";
}

export function scoreTone(score: number) {
  if (score >= 75) return "text-emerald-600";
  if (score >= 55) return "text-amber-600";
  if (score >= 35) return "text-orange-600";
  return "text-rose-600";
}
