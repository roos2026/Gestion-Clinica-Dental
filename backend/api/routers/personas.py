from fastapi import APIRouter, HTTPException, status, Depends
from typing import List

from api.schemas.persona import PersonaCrear, PersonaRespuesta
from casos_de_uso.persona.repositorio_persona import RepositorioPersona
from casos_de_uso.persona.crear_persona import CrearPersona
from casos_de_uso.persona.obtener_persona import ObtenerPersona
from casos_de_uso.persona.listar_personas import ListarPersonas
from casos_de_uso.persona.eliminar_persona import EliminarPersona
from casos_de_uso.persona.actualizar_persona import ActualizarPersona
from infraestructura.di_container import obtener_repositorio_persona
from dominio.excepciones import PersonaNoEncontradaError, FechaInvalidaError
from api.auth import verificar_token
router = APIRouter(
    prefix="/personas",
    tags=["Personas"],
    dependencies=[Depends(verificar_token)]  # Protege todas las rutas con autenticación JWT
)

@router.post("/", response_model=PersonaRespuesta, status_code=status.HTTP_201_CREATED)
def crear_persona(datos: PersonaCrear, repo: RepositorioPersona = Depends(obtener_repositorio_persona)):
    caso_uso = CrearPersona(repo)
    try:
        persona = caso_uso.ejecutar(
            nombre=datos.nombre,
            fecha_nacimiento=datos.fecha_nacimiento,
            genero=datos.genero,
            email=datos.email,
            telefono=datos.telefono,
            direccion=datos.direccion,
            documento_tipo=datos.documento_tipo,
            documento_numero=datos.documento_numero
        )
        return persona
    except FechaInvalidaError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[PersonaRespuesta])
def listar_personas(repo: RepositorioPersona = Depends(obtener_repositorio_persona)):
    caso_uso = ListarPersonas(repo)
    return caso_uso.ejecutar()

@router.get("/{persona_id}", response_model=PersonaRespuesta)
def obtener_persona(persona_id: int, repo: RepositorioPersona = Depends(obtener_repositorio_persona)):
    caso_uso = ObtenerPersona(repo)
    persona = caso_uso.ejecutar(persona_id)
    if not persona:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Persona no encontrada")
    return persona

@router.put("/{persona_id}", response_model=PersonaRespuesta)
def actualizar_persona(persona_id: int, datos: PersonaCrear, repo: RepositorioPersona = Depends(obtener_repositorio_persona)):
    caso_uso = ActualizarPersona(repo)
    try:
        persona = caso_uso.ejecutar(
            id=persona_id,
            nombre=datos.nombre,
            fecha_nacimiento=datos.fecha_nacimiento,
            genero=datos.genero,
            email=datos.email,
            telefono=datos.telefono,
            direccion=datos.direccion,
            documento_tipo=datos.documento_tipo,
            documento_numero=datos.documento_numero
        )
        return persona
    except PersonaNoEncontradaError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except FechaInvalidaError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/{persona_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_persona(persona_id: int, repo: RepositorioPersona = Depends(obtener_repositorio_persona)):
    caso_uso = EliminarPersona(repo)
    try:
        caso_uso.ejecutar(persona_id)
    except PersonaNoEncontradaError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))