from backend.services.agent import SarahAgent
from backend.services.memory import ConversationMemory

agent = SarahAgent()

memory = ConversationMemory()

reply = agent.chat(
    "Show me 3 BHK apartments in Jaipur under 80 lakh.",
    memory,
)

print("\nSarah:\n")
print(reply)