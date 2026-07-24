import { useQuery } from "@tanstack/react-query";
import { getLeads } from "@/api/leads";

export function useLeads() {
  return useQuery({
    queryKey: ["leads"],
    queryFn: async () => {
      const result = await getLeads();

      console.log("Leads Hook Result:", result);
      console.log("Is Array:", Array.isArray(result));

      return result;
    },
  });
}