import json

from backend.prompts.lead_insights import LEAD_INSIGHTS_PROMPT
from backend.schemas.lead_insights import LeadInsightsSchema
from backend.services.llm import OpenRouterLLM


class LLMExtractor:

    def __init__(self):
        self.llm = OpenRouterLLM()

    async def extract(
        self,
        transcript: str,
    ) -> LeadInsightsSchema:

        messages = [
            {
                "role": "system",
                "content": LEAD_INSIGHTS_PROMPT,
            },
            {
                "role": "user",
                "content": transcript,
            },
        ]

        response = self.llm.chat(
            messages=messages,
            temperature=0,
            max_tokens=500,
        )

        content = response.choices[0].message.content

        data = json.loads(content)

        return LeadInsightsSchema.model_validate(data)