"""
API padrón electoral Costa Rica.
"""
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from api.database import database
from api.schemas import Persona

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

exceptions = {
    "PersonaNoEncontrada": HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                         detail="E001: Persona no encontrada"),
    "FormatoCedulaNoValida": HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                           detail="E002: Formato de cédula no válido"),
}

padron = database["padron"]

@app.get("/padron/cedula/{cedula:str}", response_model=Persona)
def obtener_por_cedula(cedula: str):
    """
    GET - Obtener persona por número de cédula.

    Formato de la cédula: numero de cédula sin guiones, sin puntos y longitud igual a 9.
    """
    if not cedula.isdigit() or len(cedula) != 9:
        raise exceptions["FormatoCedulaNoValida"]

    person = padron.find_one({"cedula": cedula}) or \
              padron.find_one({"cedula": int(cedula)})

    if not person:
        raise exceptions["PersonaNoEncontrada"]

    return person
