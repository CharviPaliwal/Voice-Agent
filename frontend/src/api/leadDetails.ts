import api from "./client";

export async function getLead(id: string) {
  const { data } =await api.get(`/leads/${id}`);
  return data;
}

export async function updateLead(
  id: string,
  payload: any
) {
  const { data } = await api.patch(
    `/leads/${id}`,
    payload
  );

  return data;
}