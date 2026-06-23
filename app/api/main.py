from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "QA Copilot is running - V0.2"}
