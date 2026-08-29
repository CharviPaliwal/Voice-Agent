from backend.services.agent import BateyAgent
from backend.services.memory import ConversationMemory

agent = BateyAgent()

memory = ConversationMemory()

reply = agent.chat(
    "Show me 3 BHK apartments in Jaipur under 80 lakh.",
    memory,
)

print("\nBatey:\n")
print(reply)
