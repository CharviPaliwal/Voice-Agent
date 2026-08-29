import { useQuery } from "@tanstack/react-query";
import { getRecentCalls } from "@/api/dashboard";

export function useRecentCalls() {
  return useQuery({
    queryKey: ["recent-calls"],
    queryFn: async () => {
      const result = await getRecentCalls();

      console.log("React Query Result:", result);
      console.log("Is Array:", Array.isArray(result));
      console.log("Type:", typeof result);

      return result;
    },
  });
}