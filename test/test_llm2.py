from backend.services.llm import OpenRouterLLM

llm = OpenRouterLLM()

response = llm.chat(
    [
        {
            "role": "user",
            "content": "Say hello."
        }
    ]
)

print(response.choices[0].message.content)