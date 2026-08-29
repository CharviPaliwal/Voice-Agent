import api from "./client";
import type { UpdateLeadPayload } from "@/types/data";

export async function getLead(id: string) {
  const { data } =await api.get(`/leads/${id}`);
  return data;
}

export async function updateLead(
  id: string,
  payload: UpdateLeadPayload
) {
  const { data } = await api.patch(
    `/leads/${id}`,
    payload
  );

  return data;
}
