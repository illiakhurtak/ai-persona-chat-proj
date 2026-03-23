import httpx
from app.core.config import settings

class LLMService:
    def __init__(self):
        self.api_key = settings.GROQ_API_KEY
        self.url = "https://openrouter.ai/api/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    async def generate_reply(self, persona_name: str, system_prompt: str, history: list) -> str:
        payload = {
            "model": settings.MODEL_NAME,
            "messages": [
                {"role": "system", "content": f"Твоє ім'я {persona_name}. {system_prompt}"},
                
            ] + history,
            "temperature": 0.8  
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(self.url, headers=self.headers, json=payload, timeout=30.0)
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"]
            except Exception as e:
                return f"Помилка зв'язку з AI: {str(e)}"
            
llm_service = LLMService()