"""Batey's tool-enabled conversational agent."""

import json
import logging

from backend.services.llm import OpenRouterLLM
from backend.services.tool_schema import TOOLS
from backend.services.prompts.system_prompt import SYSTEM_PROMPT
from backend.services.rag.context_builder import build_context
from backend.services.tools.router import execute_tool
from backend.services.greeting_service import build_greeting

logger = logging.getLogger(__name__)
MAX_TOOL_ROUNDS = 3
FALLBACK_REPLY = "I’m sorry, I had trouble checking that just now. Could you please repeat your preference, and I’ll help with the best available options?"
KNOWLEDGE_INTENT_TERMS = {
    "builder", "rera", "possession", "loan", "finance", "registration",
    "documentation", "buying process", "company", "school", "hospital",
    "appreciation", "rental", "safety",
}


class BateyAgent:
    def __init__(self):
        self.llm = OpenRouterLLM()

    def build_messages(self, user_message, memory, settings=None):
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        if settings is not None:
            messages.append({"role": "system", "content": (
                f"Current agent identity: company={settings.company_name}; "
                f"introduction_mode={settings.introduction_mode}. "
                f"The configured opening already played was: {build_greeting(settings)!r}. "
                "Keep identity independent of the selected TTS voice."
            )})
        # Vector retrieval requires a remote embedding request. Discovery and
        # property-search turns do not need it because live inventory is fetched
        # through tools, so only retrieve factual knowledge when it is relevant.
        if self._needs_knowledge_context(user_message):
            context = build_context(user_message, getattr(settings, "rag_retrieval_limit", 3))
            if context:
                messages.append({"role": "system", "content": f"Relevant knowledge base context:\n{context}"})
        messages.extend(memory.history())
        messages.append({"role": "user", "content": user_message})
        # Providers measure tokens differently, so use a conservative character
        # approximation to keep conversational context within the business
        # budget while retaining system instructions and the newest turn.
        budget = getattr(settings, "conversation_token_budget", None)
        if budget:
            max_characters = max(2000, int(budget) * 4)
            while len(str(messages)) > max_characters:
                removable = next((index for index, message in enumerate(messages[:-1]) if message.get("role") != "system"), None)
                if removable is None:
                    break
                messages.pop(removable)
        return messages

    @staticmethod
    def _needs_knowledge_context(user_message):
        text = (user_message or "").lower()
        return any(term in text for term in KNOWLEDGE_INTENT_TERMS)

    @staticmethod
    def update_memory(memory, user_message, assistant_message):
        memory.add_user(user_message)
        memory.add_assistant(assistant_message)

    def _call_llm(self, messages, settings=None):
        return self.llm.chat(messages=messages, tools=TOOLS, tool_choice="auto", max_tokens=getattr(settings, "max_response_tokens", 120), model=getattr(settings, "model", None))

    @staticmethod
    def _tool_arguments(tool_call):
        raw_arguments = tool_call.function.arguments or "{}"
        try:
            parsed = json.loads(raw_arguments)
            if not isinstance(parsed, dict):
                raise ValueError("Tool arguments must be an object")
            return {key: value for key, value in parsed.items() if value not in (None, "", [], {})}
        except (TypeError, ValueError, json.JSONDecodeError) as error:
            logger.warning("tool_arguments_invalid tool=%s error=%s", tool_call.function.name, error)
            return {}

    def _execute_tool_calls(self, assistant_message, messages):
        tool_calls = assistant_message.tool_calls or []
        if not tool_calls:
            return False

        messages.append(assistant_message.model_dump())
        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            arguments = self._tool_arguments(tool_call)
            if tool_name == "search_properties":
                # Phone recommendations are intentionally concise. This also
                # prevents a large inventory result from inflating the follow-up
                # LLM request while leaving the underlying search API unchanged.
                try:
                    requested_limit = int(arguments.get("limit", 3))
                except (TypeError, ValueError):
                    requested_limit = 3
                arguments["limit"] = min(max(requested_limit, 1), 3)
            try:
                result = execute_tool(tool_name, arguments)
                logger.info("tool_completed tool=%s", tool_name)
            except Exception:
                logger.exception("tool_failed tool=%s", tool_name)
                result = {"error": "The requested lookup is temporarily unavailable. Continue the conversation and ask for any missing requirement."}

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(self._tool_result_for_model(tool_name, result), default=str, separators=(",", ":")),
            })
        return True

    @staticmethod
    def _tool_result_for_model(tool_name, result):
        """Keep tool context useful but small enough for fast voice turns."""
        if tool_name != "search_properties" or not isinstance(result, list):
            return result

        return [
            {
                "property_id": item.get("property_id"),
                "project_name": item.get("project_name"),
                "builder_name": item.get("builder_name"),
                "property_type": item.get("property_type"),
                "bedrooms": item.get("bedrooms"),
                "price": item.get("price"),
                "city": item.get("city"),
                "locality": item.get("locality"),
                "area_sqft": item.get("area_sqft"),
                "furnishing": item.get("furnishing"),
                "amenities": (item.get("amenities") or [])[:5],
                "status": item.get("status"),
            }
            for item in result
        ]

    def chat(self, user_message, memory):
        return self.chat_with_usage(user_message, memory)[0]

    def chat_with_usage(self, user_message, memory, settings=None):
        """Return a concise reply without allowing a recoverable lookup failure to end a call."""
        if settings is not None:
            memory.max_messages = max(2, int(settings.context_window_size))
        messages = self.build_messages(user_message, memory, settings)
        usage_records = []
        try:
            for _ in range(MAX_TOOL_ROUNDS):
                response = self._call_llm(messages, settings)
                assistant_message = response.choices[0].message
                usage_records.append({"usage": getattr(response, "usage", None), "prompt_text": str(messages), "completion_text": assistant_message.content or ""})
                if not assistant_message.tool_calls:
                    final_response = (assistant_message.content or "").strip() or FALLBACK_REPLY
                    self.update_memory(memory, user_message, final_response)
                    return final_response, usage_records
                self._execute_tool_calls(assistant_message, messages)

            logger.warning("tool_round_limit_reached")
            final_response = "I found a few details to review. May I confirm your preferred location or budget so I can narrow the options for you?"
        except Exception:
            logger.exception("agent_turn_failed")
            final_response = FALLBACK_REPLY

        self.update_memory(memory, user_message, final_response)
        return final_response, usage_records
