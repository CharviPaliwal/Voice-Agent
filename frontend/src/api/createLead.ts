import api from "./client";

export interface CreateLeadRequest {
  name: string;
  phone: string;
  email: string;
  city: string;
  budget: string;
  property_type: string;
  bedrooms: string;
  source: string;
  notes: string;
  auto_call_mode?: "default" | "immediate" | "scheduled" | "none";
  auto_call_delay_minutes?: number;
  auto_call_scheduled_at?: string;
}

export async function createLead(data: CreateLeadRequest) {
  const response = await api.post("/leads", data);
  return response.data;
}
