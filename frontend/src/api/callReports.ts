import api from "./client";

export async function getCallReport(callSessionId: string) {
  const { data } = await api.get(`/call-reports/${callSessionId}`);
  return data;
}

export async function getRecentCallReports() {
  const { data } = await api.get("/call-reports/recent");
  return data;
}

export async function getLeadCallReports(leadId: string) {
  const { data } = await api.get(`/call-reports/lead/${leadId}`);
  return data;
}

export async function regenerateCallReport(callSessionId: string) {
  const { data } = await api.post(`/call-reports/${callSessionId}/regenerate`);
  return data;
}
