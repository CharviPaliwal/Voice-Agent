"""
services/llm.py

Thin wrapper around the OpenRouter Chat Completions API.

Responsibilities:
- Create the OpenAI client
- Send chat completion requests
- Return raw responses (including tool calls)

This module DOES NOT:
- Execute tools
- Manage memory
- Build RAG context
"""

from openai import OpenAI
import logging
from time import perf_counter
from backend.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_MODEL,
)

logger = logging.getLogger(__name__)


class OpenRouterLLM:
    """
    Thin wrapper over OpenRouter.
    """

    def __init__(self):

        if not OPENROUTER_API_KEY:
            raise ValueError("OPENROUTER_API_KEY is missing.")
        if not OPENROUTER_MODEL:
            raise ValueError("OPENROUTER_MODEL is missing.")

        self.client = OpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url="https://openrouter.ai/api/v1",
            timeout=20.0,
            max_retries=1,
        )

        self.model = OPENROUTER_MODEL

    def chat(
        self,
        messages,
        tools=None,
        tool_choice="auto",
        temperature=0.2,
        max_tokens=50,
        response_format=None,
        stream=False,
        model=None,
    ):
        """
        Generic OpenRouter chat completion wrapper.

        Supports normal chat, tool calling, structured JSON responses, and
        OpenRouter/OpenAI-compatible streaming. Existing callers remain
        non-streaming; callers that pass stream=True receive the SDK stream.
        """

        kwargs = {
            "model": model or self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        if tools:
            kwargs["tools"] = tools
            kwargs["tool_choice"] = tool_choice

        if response_format:
            kwargs["response_format"] = response_format
        if stream:
            kwargs["stream"] = True

        try:
            logger.info("llm_request model=%s messages=%s tools=%s", model or self.model, len(messages), bool(tools))
            started_at = perf_counter()
            response = self.client.chat.completions.create(
                **kwargs
            )
            logger.info("llm_response model=%s duration_ms=%s", model or self.model, round((perf_counter() - started_at) * 1000))
            return response

        except Exception:
            logger.exception("llm_request_failed model=%s", self.model)
            raise
