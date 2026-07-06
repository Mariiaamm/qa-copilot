from fastapi import FastAPI
from app.api.routes import router
from app.api.exceptions import register_exceptions_handlers

app = FastAPI()
app.include_router(router)
register_exceptions_handlers(app)

