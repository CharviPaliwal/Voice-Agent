import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { getCallReport, getLeadCallReports, getRecentCallReports, regenerateCallReport } from "@/api/callReports";

export function useCallReport(callSessionId?: string) {
  return useQuery({
    queryKey: ["call-report", callSessionId],
    queryFn: () => getCallReport(callSessionId!),
    enabled: Boolean(callSessionId),
    retry: false,
    refetchInterval: (query) => {
      const status = (query.state.data as { report_status?: string } | undefined)?.report_status;
      return status === "pending" || status === "generating" ? 2_500 : false;
    },
  });
}

export function useRecentCallReports() {
  return useQuery({ queryKey: ["recent-call-reports"], queryFn: getRecentCallReports, retry: false });
}

export function useLeadCallReports(leadId?: string) {
  return useQuery({ queryKey: ["lead-call-reports", leadId], queryFn: () => getLeadCallReports(leadId!), enabled: Boolean(leadId), retry: false });
}

export function useRegenerateCallReport() {
  const queryClient = useQueryClient();
  return useMutation({ mutationFn: regenerateCallReport, onSuccess: (_, callSessionId) => { queryClient.invalidateQueries({ queryKey: ["call-report", callSessionId] }); queryClient.invalidateQueries({ queryKey: ["recent-call-reports"] }); } });
}
