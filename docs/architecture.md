## QA Copilot Architecture v0.3

   1. Presentation Layer (UI - Streamlit)
      Provides user interface for entering test requirements (title + description)
      Sends requests to backend API
      Displays generated test cases in a structured format
      Handles API responses and error states safely
   2. API Layer (FastAPI)
      Exposes HTTP endpoints for the system
      Validates incoming requests using Pydantic schemas
      Transforms service responses into HTTP responses
      Handles exceptions and returns consistent error messages
   3. Service Layer (Core Orchestration)
      Central business logic layer
      Orchestrates full test case generation workflow
      Coordinates communication between API, AI, and parser layers
      Keeps API layer thin and focused only on transport logic
   4. AI Layer (LLM Integration)
      Responsible for interacting with OpenAI (or other LLM providers)
      Builds prompts using structured input
      Sends requests to the model and returns raw responses
      Isolated from business logic to ensure flexibility and reusability
   5. Parsing & Validation Layer
      Parses raw AI responses (JSON strings) into structured objects
      Validates output using Pydantic schemas (AITestCase)
      Handles malformed or invalid AI responses
      Ensures consistent data format for downstream layers
   6. Domain Models (Schemas)
      Defines core data structures used across the system:
      Requirement – input model from UI/API
      AITestCase – structured AI-generated test case
      Enforces strict validation rules using Pydantic
   7. Persistence Layer (Future)
      Planned integration with PostgreSQL or lightweight DB
      Will store:
      requirements history
      generated test cases
      Enables analytics and traceability of generated data
   8. Future Enhancements (Intelligence Layer)
      Retrieval-Augmented Generation (RAG)
      Vector database integration (e.g., FAISS, Pinecone)
      Reusable knowledge base for test case generation
      Context-aware AI improvements

## System Flow

   User Input (UI) → API Layer → Service Layer → AI Layer → Parsing & Validation → Response → UI Display

## Design Principles

   Separation of concerns between all layers
   AI logic isolated from business logic
   Strict schema validation for all inputs/outputs
   API contract consistency as a core design rule
   Extensibility for future AI and data enhancements