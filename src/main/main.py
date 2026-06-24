from fastapi import FastAPI
from src.infrastructure.controllers.loan_request_controller import router

app = FastAPI()

app.include_router(router)

@app.get("/")
async def read_root():
    return {"message": "Bienvenido a la API de gestión de préstamos"}