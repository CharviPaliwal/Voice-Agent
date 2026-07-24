import { useQuery } from "@tanstack/react-query";
import { getRecentLeads } from "@/api/dashboard";

export function useRecentLeads() {
    return useQuery({
        queryKey: ["recent-leads"],
        queryFn: getRecentLeads,
        refetchInterval: 5000,
    });
}