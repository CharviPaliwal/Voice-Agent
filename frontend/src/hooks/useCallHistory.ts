import { useQuery } from "@tanstack/react-query";
import { getCallHistory } from "@/api/calls";

export function useCallHistory() {
  return useQuery({
    queryKey: ["call-history"],
    queryFn: getCallHistory,
  });
}