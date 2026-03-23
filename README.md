# AI Persona Roleplay API 🎭🧠

A scalable RESTful backend service for AI-driven roleplay characters, featuring Retrieval-Augmented Generation (RAG) for deep character lore and memory.

## 🚀 Features
* **Roleplay Engine:** Dynamic system prompt generation based on character selection (e.g., Stella, Lilith).
* **RAG Integration:** Uses vector search to retrieve character-specific lore and inject it into the LLM context.
* **Strict Validation:** Request/Response validation and cross-field business logic rules using Pydantic V2.
* **Asynchronous LLM Calls:** Non-blocking API requests via `httpx` to OpenRouter (optimized for fast inference models like Qwen).
* **Containerized:** Fully Dockerized for seamless deployment.

## 🛠️ Tech Stack
* **Framework:** Python 3.11, FastAPI, Pydantic V2
* **AI & NLP:** LangChain, HuggingFace Embeddings (`paraphrase-multilingual-MiniLM`), ChromaDB
* **LLM Provider:** OpenRouter API 
* **Infrastructure:** Docker, Uvicorn

## 📂 Project Architecture
The project follows a modular, clean architecture approach:
```text
app/
├── core/           # Configuration and environment variables
├── schemas/        # Pydantic models for request/response validation
├── services/       # Business logic (LLM, RAG, History)
├── main.py         # FastAPI application entry point
Dockerfile          # Container configuration
```

## ⚙️ Quick Start (Docker)

### 1. Clone the repository
Download the project to your local machine and navigate into the directory:

```bash
git clone https://github.com/illiakhurtak/ai-persona-chat-proj.git
cd ai-persona-chat-proj
```

### 2. Set up environment variables
Create a `.env` file in the root directory and add your OpenRouter API key:

```plaintext
OPENROUTER_API_KEY=your_secret_key_here
```

### 3. Build and run via Docker
Build the Docker image and start the container. The server will be exposed on port `5001`.

```bash
docker build -t ai-persona-api .
docker run -d -p 5001:5000 --env-file .env ai-persona-api
```

### 4. Usage
- **API Docs:** Open Swagger UI at `http://localhost:5001/docs` to test the endpoints.
- **Frontend UI:** Open the `index.html` file in your browser to interact with the characters.
