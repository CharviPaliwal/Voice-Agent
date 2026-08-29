import { useMutation, useQueryClient } from "@tanstack/react-query";
import { updateLead } from "@/api/leadDetails";
import type { UpdateLeadPayload } from "@/types/data";

export function useUpdateLead(id: string) {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (payload: UpdateLeadPayload) => updateLead(id, payload),

    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["lead", id],
      });

      queryClient.invalidateQueries({
        queryKey: ["leads"],
      });
    },
  });
}
