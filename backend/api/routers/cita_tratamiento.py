from fastapi import APIRouter, HTTPException, status, Depends
from api.schemas.cita_tratamiento import CitaTratamientoCrear, CitaTratamientoRespuesta
from infraestructura.di_container import (
    obtener_repositorio_cita_tratamiento,
    obtener_repositorio_cita,
    obtener_repositorio_tratamiento
)
from casos_de_uso.cita_tratamiento.crear_CitaTratamiento import CrearCitaTratamiento
from casos_de_uso.cita_tratamiento.listar_CitaTratamientos import ListarCitaTratamientos
from casos_de_uso.cita_tratamiento.eliminar_CitaTratamiento import CancelarCitaTratamiento
from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento
from dominio.excepciones import CitaNoEncontradaError, TratamientoNoEncontradoError
from api.auth import verificar_token

router = APIRouter(
    prefix="/citatratamientos",
    tags=["CitaTratamiento"],
    dependencies=[Depends(verificar_token)]  # Protege todas las rutas con autenticación JWT
)

@router.post("/", response_model=CitaTratamientoRespuesta, status_code=status.HTTP_201_CREATED)
def crear_cita_tratamiento(
    datos: CitaTratamientoCrear,
    repo_cita_tratamiento: RepositorioCitaTratamiento = Depends(obtener_repositorio_cita_tratamiento),
    repo_cita: RepositorioCita = Depends(obtener_repositorio_cita),
    repo_tratamiento: RepositorioTratamiento = Depends(obtener_repositorio_tratamiento),
):
    try:
        caso_uso = CrearCitaTratamiento(repo_cita_tratamiento, repo_cita, repo_tratamiento)
        cita_tratamiento = caso_uso.ejecutar(datos.cita_id, datos.tratamiento_id)
    
        return CitaTratamientoRespuesta(
            id=cita_tratamiento.id,
            cita_id=datos.cita_id,
            tratamiento_id=datos.tratamiento_id,
        )
    except (CitaNoEncontradaError, TratamientoNoEncontradoError) as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        print("ERROR DETALLE: ", e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/", response_model=list[CitaTratamientoRespuesta])
def listar_citas_tratamientos(repo_cita_tratamiento: RepositorioCitaTratamiento = Depends(obtener_repositorio_cita_tratamiento)):
    caso_uso = ListarCitaTratamientos(repo_cita_tratamiento)
    citas_tratamientos = caso_uso.ejecutar()
    return [
        CitaTratamientoRespuesta(
            id=ct.id,
            cita_id=ct.cita.id,
            tratamiento_id=ct.tratamiento.id,
        )
        for ct in citas_tratamientos
    ]

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_cita_tratamiento(
    id: int,
    repo_cita_tratamiento: RepositorioCitaTratamiento = Depends(obtener_repositorio_cita_tratamiento)
):
    caso_uso = CancelarCitaTratamiento(repo_cita_tratamiento)
    caso_uso.ejecutar(id)
