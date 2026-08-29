import api from "./client";

export type AgentSettings = {
  conversation_mode: "efficient" | "balanced" | "high_quality";
  max_response_tokens: number;
  conversation_token_budget: number;
  context_window_size: number;
  rag_retrieval_limit: number;
  model?: string | null;
  selected_voice_id?: string | null;
  selected_voice_name?: string | null;
  voice_gender?: string | null;
  agent_display_name?: string | null;
  company_name: string;
  introduction_mode: "business_representative" | "named_representative" | "custom";
  custom_greeting?: string | null;
  greeting_preview?: string;
  auto_call_enabled: boolean;
  auto_call_delay_minutes: number;
  auto_call_retry_limit: number;
  enforcement_strategy: "warn" | "block_new_calls";
};

export type Usage = { plan_name: string; total_token_limit: number; tokens_used: number; tokens_remaining: number; usage_percentage: number; renewal_date?: string | null; plan_status: string; today_tokens: number; month_tokens: number; average_tokens_per_call: number };

export const getAgentSettings = async () => (await api.get<AgentSettings>("/agent/settings")).data;
export const updateAgentSettings = async (payload: Partial<AgentSettings>) => (await api.put<AgentSettings>("/agent/settings", payload)).data;
export const getVoices = async () => (await api.get<{ voices: Array<{ id: string; name: string; gender: string; preview_url?: string | null }> }>("/agent/voices")).data;
export const getUsage = async () => (await api.get<Usage>("/billing/usage")).data;
export const renewPlan = async () => (await api.post<Usage>("/billing/renew")).data;
export const upgradePlan = async () => (await api.post("/billing/upgrade")).data;
export const updateAutomation = async (payload: Pick<AgentSettings, "auto_call_enabled" | "auto_call_delay_minutes" | "auto_call_retry_limit">) => (await api.put("/automation/settings", payload)).data;
