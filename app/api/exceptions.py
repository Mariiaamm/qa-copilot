from fastapi import Request
from fastapi.responses import JSONResponse
from app.core.exceptions import EmptyRequirementError

def register_exceptions_handlers(app):
    @app.exception_handler(EmptyRequirementError)
    async def handle_empty_requirements(requies: Request, exc: EmptyRequirementError):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "exc": str(exc)
            }
        )
