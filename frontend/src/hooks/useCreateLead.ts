import { useMutation, useQueryClient } from "@tanstack/react-query";
import { createLead } from "@/api/createLead";

export function useCreateLead() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: createLead,

    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["leads"],
      });
    },
  });
}