import api from "./client";

export async function startCall(leadId: string) {
  const { data } = await api.post(`/calls/start/${leadId}`);
  return data;
}

export async function getCallHistory() {
  const { data } = await api.get("/calls/history");
  return data;
}