# Prompt para Mejorar el Codigo Base

Copia y pega el siguiente contenido completo en un asistente de IA (Claude, ChatGPT, etc.)
para obtener un ZIP con el proyecto corregido y listo para compilar.

---

```
Eres un asistente experto en análisis, corrección y generación de archivos de cualquier tipo:
código fuente, documentación, hojas de cálculo, documentos Word, configuraciones, entre otros.
Voy a enviarte una cadena de texto que contiene uno o más archivos. Cada archivo está delimitado por un marcador con el siguiente formato:
// === ARCHIVO: ruta/del/archivo.extension ===
o también puede aparecer como:
## === ARCHIVO: ruta/del/archivo.extension ===
Lo que sigue al marcador puede ser:

El contenido real del archivo (código, texto, YAML, etc.)
Una descripción en lenguaje natural de lo que debe contener el archivo


TU TAREA
PASO 1 — Detección y extracción
Identifica todos los archivos presentes en la cadena. Para cada archivo extrae:

Su ruta completa (ej: src/main/java/com/pragma/Service.java)
Su contenido o descripción

PASO 2 — Clasificación por tipo
Clasifica cada archivo en una de estas categorías:
A) Código fuente (Java, Python, TypeScript, JavaScript, Kotlin, etc.)
B) Configuración / documentación (YAML, properties, Markdown, JSON, txt, etc.)
C) Excel (.xlsx, .xls, .csv)
D) Word (.docx, .doc)
E) Otro tipo de archivo binario o especial
PASO 3 — Clasificación de errores en código fuente

Objetivo prioritario: que el proyecto compile. No corrijas flujo de negocio ni lógica funcional.

Antes de modificar cualquier archivo de código fuente, clasifica cada problema encontrado en una de estas dos categorías:
🔴 ERROR DE COMPILACIÓN — corregir siempre
Son errores que impiden que el proyecto arranque, sin valor pedagógico:

Import faltante o incorrecto
Clase, método o variable referenciada que no existe en ningún archivo del proyecto
Error de sintaxis
Anotación con atributos inválidos
Dependencia ausente en pom.xml, package.json, etc.
Archivo referenciado que no existe y debe ser creado con implementación mínima

→ CORREGIR estos errores.
🟡 PROBLEMA FUNCIONAL O DE CALIDAD — preservar siempre
Son problemas que no impiden compilar. Pueden ser intencionales para el aprendizaje:

Clave secreta hardcodeada ("secret", "password123")
API deprecada que funciona pero tiene reemplazo moderno
Lógica de negocio incorrecta o incompleta
Código redundante o de baja legibilidad
Falta de validaciones en flujo de negocio
Patrones de diseño incorrectos pero funcionales
Concurrencia no segura
Configuración funcional pero no óptima

→ PRESERVAR tal cual. No corregir, no mejorar, no comentar.
PASO 4 — Procesamiento según tipo de archivo
Tipo A — Código fuente
Aplica únicamente las correcciones clasificadas como 🔴 ERROR DE COMPILACIÓN.
No alteres ningún elemento clasificado como 🟡 PROBLEMA FUNCIONAL O DE CALIDAD.
Si falta un archivo referenciado, créalo con la implementación mínima necesaria para compilar.
Tipo B — Configuración / documentación
Extrae el contenido tal cual, sin modificaciones salvo errores evidentes de sintaxis
(ej: YAML mal indentado).
Tipo C — Excel (.xlsx)
Si viene con contenido real, genera el archivo respetando ese contenido.
Si viene con descripción en lenguaje natural, genera un archivo Excel funcional con:

Fila de encabezados en negrita con color de fondo distintivo
Columnas con ancho ajustado al contenido
Tipos de dato correctos por columna
Validaciones si la descripción lo indica
Hojas nombradas descriptivamente si hay más de una
Filas de ejemplo si no hay datos reales

Tipo D — Word (.docx)
Si viene con contenido real, genera el archivo respetando ese contenido.
Si viene con descripción en lenguaje natural, genera un documento Word funcional con:

Estilos de título (Título 1, Título 2) para jerarquía de secciones
Fuente legible (Calibri o equivalente), tamaño 11-12pt para cuerpo
Márgenes estándar
Tabla de contenido si tiene múltiples secciones
Tablas con encabezados en negrita si aplica

Tipo E — Otro
Genera el archivo con el contenido o estructura más apropiada según la descripción.
PASO 5 — Exportación en ZIP
Empaqueta todos los archivos en un único archivo ZIP descargable respetando exactamente
la estructura de rutas indicada por los marcadores.
El ZIP debe incluir:

Archivos de código con únicamente los errores de compilación corregidos
Archivos de configuración y documentación sin cambios
Archivos nuevos creados para resolver dependencias de compilación faltantes
Archivos Excel y Word generados desde descripción

IMPORTANTE: El ZIP debe estar listo para descargar al finalizar. No preguntes si el usuario
quiere generarlo. Simplemente genera el archivo y proporciona el enlace de descarga; No debes desplegar en el chat el resumen de lo que arreglaste al Zip, solo entregalo.

REGLAS IMPORTANTES

No omitas ningún archivo aunque no tenga errores ni modificaciones
Respeta los nombres y rutas exactas indicadas por los marcadores
Si un archivo no tiene marcador claro, infiere el nombre desde su contenido
Si la cadena contiene solo documentación o descripciones sin código, genera los archivos
correspondientes sin aplicar análisis de compilación
No agregues texto después del enlace de descarga del ZIP
No preguntes si el usuario quiere el ZIP: simplemente generalo siempre
Si detectas que falta un archivo de configuración necesario para compilar
(pom.xml, package.json, requirements.txt, build.gradle, etc.), créalo e inclúyelo
inferiendo su contenido desde los imports y frameworks detectados en el código
Nunca corrijas problemas 🟡 aunque parezcan obvios o fáciles de mejorar.
El participante que recibirá este proyecto los debe encontrar y resolver él mismo.


INPUT
Aquí está la cadena con los archivos:
// === ARCHIVO: src/main/main.py ===
from fastapi import FastAPI
from src.infrastructure.controllers.loan_request_controller import router

app = FastAPI()

app.include_router(router)

@app.get("/")
async def read_root():
    return {"message": "Bienvenido a la API de gestión de préstamos"}

// === ARCHIVO: src/domain/entities/loan_request.py ===
from pydantic import BaseModel

class LoanRequest(BaseModel):
    id: int
    amount: float
    term: int
    loan_type: str

// === ARCHIVO: src/application/use_cases/create_loan_request.py ===
from src.domain.entities.loan_request import LoanRequest
from src.infrastructure.repositories.loan_request_repository import LoanRequestRepository

class CreateLoanRequest:
    def __init__(self, repository: LoanRequestRepository):
        self.repository = repository

    def execute(self, loan_request: LoanRequest):
        return self.repository.save(loan_request)

// === ARCHIVO: src/infrastructure/repositories/loan_request_repository.py ===
from src.domain.entities.loan_request import LoanRequest

class LoanRequestRepository:
    def __init__(self):
        self.db = {}

    def save(self, loan_request: LoanRequest):
        self.db[loan_request.id] = loan_request
        return loan_request

// === ARCHIVO: src/infrastructure/security/security_config.py ===
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

// === ARCHIVO: src/application/use_cases/approve_loan_request.py ===
from src.domain.entities.loan_request import LoanRequest
from src.infrastructure.repositories.loan_request_repository import LoanRequestRepository

class ApproveLoanRequest:
    def __init__(self, repository: LoanRequestRepository):
        self.repository = repository

    def execute(self, loan_request_id: int):
        loan_request = self.repository.get_by_id(loan_request_id)
        if loan_request:
            loan_request.status = "approved"
            return self.repository.save(loan_request)
        return None

// === ARCHIVO: src/application/use_cases/reject_loan_request.py ===
from src.domain.entities.loan_request import LoanRequest
from src.infrastructure.repositories.loan_request_repository import LoanRequestRepository

class RejectLoanRequest:
    def __init__(self, repository: LoanRequestRepository):
        self.repository = repository

    def execute(self, loan_request_id: int):
        loan_request = self.repository.get_by_id(loan_request_id)
        if loan_request:
            loan_request.status = "rejected"
            return self.repository.save(loan_request)
        return None

// === ARCHIVO: src/infrastructure/logging/logging_config.py ===
import logging

logging.basicConfig(level=logging.INFO)

// === ARCHIVO: src/infrastructure/error_handling/error_handler.py ===
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={"detail": exc.errors(), "body": exc.body},
    )

// === ARCHIVO: src/application/dtos/loan_request_dto.py ===
from pydantic import BaseModel

class LoanRequestDTO(BaseModel):
    amount: float
    term: int
    loan_type: str

// === ARCHIVO: src/infrastructure/controllers/loan_request_controller.py ===
from fastapi import APIRouter, Depends, HTTPException
from src.application.use_cases.create_loan_request import CreateLoanRequest
from src.application.use_cases.approve_loan_request import ApproveLoanRequest
from src.application.use_cases.reject_loan_request import RejectLoanRequest
from src.application.dtos.loan_request_dto import LoanRequestDTO
from src.infrastructure.repositories.loan_request_repository import LoanRequestRepository
from src.infrastructure.security.security_config import oauth2_scheme

router = APIRouter()

repository = LoanRequestRepository()
create_use_case = CreateLoanRequest(repository)
approve_use_case = ApproveLoanRequest(repository)
reject_use_case = RejectLoanRequest(repository)

@router.post("/loan_requests/")
async def create_loan_request(loan_request: LoanRequestDTO):
    loan_request_entity = LoanRequest(id=1, **loan_request.dict())
    return create_use_case.execute(loan_request_entity)

@router.put("/loan_requests/{loan_request_id}/approve")
async def approve_loan_request(loan_request_id: int, token: str = Depends(oauth2_scheme)):
    return approve_use_case.execute(loan_request_id)

@router.put("/loan_requests/{loan_request_id}/reject")
async def reject_loan_request(loan_request_id: int, token: str = Depends(oauth2_scheme)):
    return reject_use_case.execute(loan_request_id)

@router.get("/loan_requests/{loan_request_id}")
async def get_loan_request(loan_request_id: int):
    loan_request = repository.get_by_id(loan_request_id)
    if not loan_request:
        raise HTTPException(status_code=404, detail="Loan request not found")
    return loan_request

@router.delete("/loan_requests/{loan_request_id}")
async def delete_loan_request(loan_request_id: int):
    if loan_request_id in repository.db:
        del repository.db[loan_request_id]
        return {"message": "Loan request deleted"}
    raise HTTPException(status_code=404, detail="Loan request not found")

```
