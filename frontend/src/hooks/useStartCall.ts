import { useMutation } from "@tanstack/react-query";
import { startCall } from "@/api/calls";

export function useStartCall() {
  return useMutation({
    mutationFn: (leadId: string) => startCall(leadId),
  });
}