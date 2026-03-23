class HistoryService:
    def __init__(self):
        self.storage = {}

    def get_history(self, user_id: str):
        return self.storage.get(user_id, [])
    
    def add_message(self, user_id: str, role: str, content: str):
        if user_id not in self.storage:
            self.storage[user_id] = []
        
        self.storage[user_id].append({"role": role, "content": content})

        if len(self.storage[user_id]) > 10:
            self.storage[user_id] = self.storage[user_id][-10:]
        
history_service = HistoryService()