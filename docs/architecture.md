## QA Copilot Architecture v0.2

1. API Layer (FastAPI)
   - receives user requests
   - validates input
   - returns responses

2. Service Layer (Core Logic)
   - business logic
   - test case generation rules (later AI)

3. AI Layer (future)
   - OpenAI / LLM integration
   - prompt management
   - response parsing

4. Data Layer
   - PostgreSQL (later)
   - stores requirements, test cases, history

5. External Tools (future)
   - RAG
   - vector DB