# QA COPILOT — AI POWERED TEST CASE GENERATOR

## OVERVIEW

    QA Copilot is a lightweight AI-powered tool that generates structured test cases from natural language requirements.

    It uses:

    FastAPI for backend API
    OpenAI for test case generation
    Pydantic for validation and schemas
    Streamlit for simple UI

    The goal of this project is to simulate a real-world QA automation assistant with clean layered architecture.

## FEATURES

    Generate test cases from plain text requirements
    AI-powered generation using OpenAI
    Structured JSON output with validation
    Clean FastAPI backend
    Streamlit UI for interaction
    Error handling and safe parsing
    Modular architecture designed for scaling

### EXAMPLE INPUT

    Login feature with valid and invalid credentials

### EXAMPLE OUTPUT

    Valid Login → User logs in successfully
    Invalid Password → Error message displayed
    Empty Credentials → Validation message displayed

## ARCHITECTURE

    Layers:

    UI Layer (Streamlit)
    User input and result display
    API Layer (FastAPI)
    Handles HTTP requests and validation
    Returns structured responses
    Service Layer
    Core orchestration logic
    Coordinates AI, parsing, and validation
    AI Layer
    OpenAI integration
    Prompt building and response generation
    Parsing & Validation Layer
    Converts raw AI output into structured objects
    Validates using Pydantic schemas
    Domain Models (Schemas)
    Requirement (input model)
    AITestCase (output model)
    Future Persistence Layer
    Planned PostgreSQL integration
    Stores generated test cases and history

## SYSTEM FLOW

    UI → API → Service → AI → Parser → Response → UI

## DESIGN PRINCIPLES

    Separation of concerns
    Strict schema validation
    Modular architecture
    Clean API contracts
    AI logic isolated from business logic
    Extensible design for future features

## TECH STACK

    Python 3.10+
    FastAPI
    Streamlit
    Pydantic
    OpenAI API
    Requests

## INSTALLATION

    git clone <your-repo-url>
    cd qa-copilot

    python -m venv venv
    activate virtual environment:

    Windows: venv\Scripts\activate
    Mac/Linux: source venv/bin/activate

    pip install -r requirements.txt

## RUN PROJECT

    Start backend:
    uvicorn app.api.app:app --reload

    Start UI:
    streamlit run app/ui/app.py

## PROJECT STRUCTURE

    app/

    api/ FastAPI layer
    core/ business logic (services)
    ai/ OpenAI client + prompts
    validation/ schemas + parser
    ui/ Streamlit frontend

## FUTURE IMPROVEMENTS

    Database integration (PostgreSQL)
    Test case history storage
    RAG-based AI enhancement
    UI improvements (cards, filters, loading states)
    Authentication layer
    CI/CD pipeline

## PURPOSE

    This project is part of a learning journey focused on:

    QA Automation Engineering
    Python backend architecture
    AI integration in testing workflows
    Real-world system design