export interface LeadRecord {
  id: string | number;
  name?: string;
  phone?: string;
  email?: string;
  city?: string;
  budget?: string | number;
  status?: string;
  source?: string;
  assigned_to?: string;
  property_type?: string;
  bedrooms?: string | number;
  notes?: string;
  created_at?: string;
  updated_at?: string;
}

export interface CallRecord {
  call_id?: string | number;
  id?: string | number;
  name?: string;
  lead_name?: string;
  phone?: string;
  city?: string;
  status?: string;
  duration?: string | number;
  started_at?: string;
  summary?: string;
}

export interface CallReportRecord {
  id: string;
  call_session_id: string;
  lead_id: string;
  lead_name?: string;
  call_status?: string;
  call_duration?: number;
  call_started_at?: string;
  report_status: "pending" | "generating" | "completed" | "failed";
  error_message?: string;
  generated_at?: string;
  executive_summary?: string;
  property_type?: string;
  preferred_location?: string;
  budget?: string;
  bedrooms?: string;
  timeline?: string;
  buying_purpose?: string;
  financing_required?: boolean;
  decision_maker?: string;
  urgency?: string;
  buying_intent?: string;
  sentiment?: string;
  lead_score?: number;
  conversation_score?: number;
  conversion_likelihood?: string;
  conversation_quality?: string;
  next_best_action?: string;
  recommended_follow_up?: string;
  confidence_score?: number;
  objections?: string[];
  questions_asked?: string[];
  preferred_amenities?: string[];
  action_items?: string[];
  risk_factors?: string[];
  positive_signals?: string[];
  negative_signals?: string[];
  recommended_properties?: string[];
  input_tokens?: number;
  output_tokens?: number;
  total_tokens?: number;
  estimated_cost?: string;
  ai_model?: string;
  conversation_mode?: string;
  voice?: string;
  transcript?: Array<{ speaker: string; message: string; created_at?: string }>;
}

export type UpdateLeadPayload = Pick<LeadRecord, "name" | "phone" | "email" | "city" | "budget" | "property_type" | "bedrooms" | "status" | "assigned_to" | "notes">;
