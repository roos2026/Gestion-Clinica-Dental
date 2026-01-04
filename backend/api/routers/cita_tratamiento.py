from fastapi import APIRouter, HTTPException, status, Depends
from api.schemas.cita_tratamiento import CitaTratamientoCrear, CitaTratamientoRespuesta
from infraestructura.di_container import (
    obtener_repositorio_cita_tratamiento,
    obtener_repositorio_cita,
    obtener_repositorio_tratamiento
)
from casos_de_uso.cita_tratamiento.crear_CitaTratamiento import CrearCitaTratamiento
from casos_de_uso.cita_tratamiento.listar_CitaTratamientos import ListarCitaTratamientos
from casos_de_uso.cita_tratamiento.cancelar_CitaTratamiento import CancelarCitaTratamiento
from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento


router = APIRouter(
    prefix="/citatratamientos",
    tags=["CitaTratamiento"]
)

@router.post("/", response_model=CitaTratamientoRespuesta, status_code=status.HTTP_201_CREATED)
def crear_cita_tratamiento(
    datos: CitaTratamientoCrear,
    repo_cita_tratamiento: RepositorioCitaTratamiento = Depends(obtener_repositorio_cita_tratamiento),
    repo_cita: RepositorioCita = Depends(obtener_repositorio_cita),
    repo_tratamiento: RepositorioTratamiento = Depends(obtener_repositorio_tratamiento),
):
    cita = repo_cita.obtener_por_id(datos.cita_id)
    tratamiento = repo_tratamiento.obtener_por_id(datos.tratamiento_id)

    if not cita:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    if not tratamiento:
        raise HTTPException(status_code=404, detail="Tratamiento no encontrado")

    caso_uso = CrearCitaTratamiento(repo_cita_tratamiento)
    cita_tratamiento = caso_uso.ejecutar(cita, tratamiento, datos.reseña)

    return CitaTratamientoRespuesta(
        cita_id=cita_tratamiento.cita.id,
        tratamiento_id=cita_tratamiento.tratamiento.id,
        reseña=cita_tratamiento.reseña,
    )


@router.get("/", response_model=list[CitaTratamientoRespuesta])
def listar_citas_tratamientos(repo_cita_tratamiento: RepositorioCitaTratamiento = Depends(obtener_repositorio_cita_tratamiento)):
    caso_uso = ListarCitaTratamientos(repo_cita_tratamiento)
    citas_tratamientos = caso_uso.ejecutar()
    return [
        CitaTratamientoRespuesta(
            cita_id=ct.cita.id,
            tratamiento_id=ct.tratamiento.id,
            reseña=ct.reseña,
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
