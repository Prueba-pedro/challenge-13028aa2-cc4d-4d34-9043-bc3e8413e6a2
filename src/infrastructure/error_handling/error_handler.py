from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={"detail": exc.errors(), "body": exc.body},
    )