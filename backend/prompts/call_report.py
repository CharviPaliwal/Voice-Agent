CALL_REPORT_PROMPT = """
You analyze a completed real-estate sales call for a CRM. Use only facts stated in the transcript. Do not invent properties, names, budgets, or commitments.

Return strict JSON with exactly these keys:
executive_summary, property_type, preferred_location, budget, bedrooms, timeline, buying_purpose, financing_required, decision_maker, urgency, buying_intent, sentiment, lead_score, conversation_score, conversion_likelihood, conversation_quality, next_best_action, recommended_follow_up, confidence_score, objections, questions_asked, preferred_amenities, action_items, risk_factors, positive_signals, negative_signals, recommended_properties.

All text fields (including budget, bedrooms, and conversation_quality) must be strings or null. Format budget as a readable string such as "₹1 crore" or "₹80 lakh–₹1 crore"; never return a budget object. Scores must be integers from 0 to 100. Use null for unknown scalar values and [] for unknown lists. Keep the executive summary concise and practical.
"""
