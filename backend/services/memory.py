class ConversationMemory:
    def __init__(self, max_messages=24):
        self.messages = []
        self.max_messages = max_messages

    def add_user(self, message):
        self.messages.append({
            "role": "user",
            "content": message
        })

    def add_assistant(self, message):
        self.messages.append({
            "role": "assistant",
            "content": message
        })

    def history(self):
        return self.messages[-self.max_messages:]

    def clear(self):
        self.messages = []
