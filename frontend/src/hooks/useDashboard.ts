import { useQuery } from "@tanstack/react-query";
import {
  getDashboardStats,
  getRecentCalls,
  getRecentLeads,

} from "@/api/dashboard";

export function useDashboardStats() {
  return useQuery({
    queryKey: ["dashboard-stats"],
    queryFn: getDashboardStats,
  });
}

export function useRecentCalls() {
  return useQuery({
    queryKey: ["recent-calls"],
    queryFn: getRecentCalls,
  });
}

export function useRecentLeads() {
  return useQuery({
    queryKey: ["recent-leads"],
    queryFn: getRecentLeads,
  });
}

