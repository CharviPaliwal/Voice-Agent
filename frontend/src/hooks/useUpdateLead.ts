import { useMutation, useQueryClient } from "@tanstack/react-query";
import { updateLead } from "@/api/leadDetails";

export function useUpdateLead(id: string) {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (payload: any) => updateLead(id, payload),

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