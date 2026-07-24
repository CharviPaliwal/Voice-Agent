"""
services/agent.py

Sarah AI Agent

Coordinates:
- RAG
- Memory
- LLM
- Tool Calling
"""

import json

from backend.services.llm import OpenRouterLLM
from backend.services.tool_schema import TOOLS
from backend.services.prompts.system_prompt import SYSTEM_PROMPT
from backend.services.rag.context_builder import build_context
from backend.services.tools.router import execute_tool


class SarahAgent:

    def __init__(self):
        self.llm = OpenRouterLLM()

    def build_messages(self, user_message, memory):

        context = build_context(user_message)

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "system",
                "content": f"Knowledge Base:\n\n{context}",
            },
        ]

        messages.extend(memory.history())

        messages.append(
            {
                "role": "user",
                "content": user_message,
            }
        )

        return messages

    def update_memory(
        self,
        memory,
        user_message,
        assistant_message,
    ):

        memory.add_user(user_message)
        memory.add_assistant(assistant_message)

    def _call_llm(self, messages):

        return self.llm.chat(
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )

    def _execute_tool_calls(
        self,
        assistant_message,
        messages,
    ):

        tool_calls = assistant_message.tool_calls

        if not tool_calls:
            return False

        messages.append(
            assistant_message.model_dump()
        )

        for tool_call in tool_calls:

            tool_name = tool_call.function.name

            try:

                arguments = {
                  key: value
                  for key, value in arguments.items()
                    if value not in (
                      None,
                        "",
                        [],
                        {},
                        0,
                        )
                }

            except Exception:

                arguments = {}

            try:

                result = execute_tool(
                    tool_name,
                    arguments,
                )

            except Exception as e:

                result = {
                    "error": str(e)
                }

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(
                        result,
                        default=str,
                        indent=2,
                    ),
                }
            )

        return True
    def chat(
        self,
        user_message,
        memory,
    ):
        """
        Main reasoning loop.

        1. Build conversation
        2. Call GPT
        3. Execute tools (if any)
        4. Repeat until GPT returns a final answer
        """

        messages = self.build_messages(
            user_message,
            memory,
        )

        while True:

            response = self._call_llm(messages)

            assistant_message = response.choices[0].message

            # No tool calls -> final response
            if not assistant_message.tool_calls:

                final_response = assistant_message.content or ""

                self.update_memory(
                    memory,
                    user_message,
                    final_response,
                )

                return final_response

            # Execute tools
            self._execute_tool_calls(
                assistant_message,
                messages,
            )    