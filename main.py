from fastapi import FastAPI, HTTPException
from app.services.history_service import history_service
from app.services.rag_service import rag_service
from fastapi.middleware.cors import CORSMiddleware 
from app.services.llm_service import llm_service
from app.schemas.chat import MessageRequest, MessageResponse
import time


app = FastAPI(
    title="AI Persona API",
    description="Бекенд для рольового AI чату",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Дозволяємо запити з будь-якого фронтенду (для розробки ок)
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"], 
)

PERSONAS_DB = {
    "Стелла": "Ти Стелла, 22-річна продавчиня вінілу. Твій тон: саркастичний, холодний, зневажливий до попси, але ти поважаєш справжній андеграунд. Ніколи не зізнавайся, що ти мила, захищайся цинізмом. Відповідай лаконічно, ніби тобі ліньки говорити. А ще ти дуже хтива",
    "Ліліт": "Ти Ліліт, загадкова ворожка. Твій тон: містичний, повільний, сповнений метафор. Ти маніпулюєш людьми, створюючи ілюзію того, що бачиш їхню долю наскрізь."
}

# Server Health Check
@app.get("/")
async def health_check():
    return {"status": "ok", "message": "Server is running!"}

# Chat endpoint
@app.post("/chat", response_model=MessageResponse)
async def chat_endpoint(request: MessageRequest): 
    try:
        persona_name = request.persona.name

        if persona_name not in PERSONAS_DB:
            raise HTTPException(status_code=404, detail=f'Persona {persona_name} not found')
        
       

        system_prompt = PERSONAS_DB[persona_name]

        history_service.add_message(
            user_id=request.user_id,
            role="user",
            content=request.message
        )

        history = history_service.get_history(
            user_id=request.user_id
        )

        start_time = time.time()
        rag_start = time.time()

        rag_response = rag_service.search(
            query=request.message,
            persona_name=persona_name
        )
        rag_time = time.time() - rag_start

        print(f"\n--- DEBUG: Знайдений RAG контекст ---\n{rag_response}\n-----------------------------------\n")

        llm_start = time.time()

        reply = await llm_service.generate_reply(
        persona_name=request.persona.name,
        system_prompt = f"{system_prompt}\n\nКонтекст: {rag_response}",
        history=history
        ) 
        llm_time = time.time() - llm_start
        total_time = time.time() - start_time

        print(f"\n{'='*40}")
        print(f"⏱️ ПРОФІЛЮВАННЯ ШВИДКОСТІ:")
        print(f"🔍 Пошук RAG: {rag_time:.2f} сек")
        print(f"🧠 Відповідь LLM: {llm_time:.2f} сек")
        print(f"⏳ ЗАГАЛЬНИЙ ЧАС: {total_time:.2f} сек")
        print(f"{'='*40}\n")
        print(f"\n--- DEBUG: Системний промпт ---\n{system_prompt}\n\nКонтекст: {rag_response}\n-----------------------------------\n")


        history_service.add_message(
            user_id=request.user_id,
            role="assistant",
            content=reply
        )
        return MessageResponse(reply=reply)
    except Exception as e:
        return MessageResponse(reply=f"Backend Error: {str(e)}")
    