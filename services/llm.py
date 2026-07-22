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
from config import (
    OPENROUTER_API_KEY,
    OPENROUTER_MODEL,
)


class OpenRouterLLM:
    """
    Thin wrapper over OpenRouter.
    """

    def __init__(self):

        if not OPENROUTER_API_KEY:
            raise ValueError(
                "OPENROUTER_API_KEY is missing."
            )

        self.client = OpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url="https://openrouter.ai/api/v1",
        )

        self.model = OPENROUTER_MODEL

    def chat(
    self,
    messages,
    tools=None,
    tool_choice="auto",
    temperature=0.2,
    max_tokens=120,
):
        """
        Send a chat completion request.

        Parameters
        ----------
        messages : list
            OpenAI-format messages

        tools : list | None
            Tool schema definitions

        tool_choice : str
            "auto", "none", or a forced tool

        Returns
        -------
        ChatCompletion
        """

        kwargs = {
    "model": self.model,
    "messages": messages,
    "temperature": temperature,
    "max_tokens": max_tokens,
}

        if tools:
            kwargs["tools"] = tools
            kwargs["tool_choice"] = tool_choice

        try:
          print("\nSending request to OpenRouter...")
          response = self.client.chat.completions.create(
            **kwargs
    )

          return response

        except Exception as e:

          print(f"LLM Error: {e}")

          raise