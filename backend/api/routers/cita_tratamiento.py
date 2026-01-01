from fastapi import APIRouter, HTTPException, status, Depends
from api.schemas.cita_tratamiento import CitaTratamientoCrear, CitaTratamientoRespuesta
from infraestructura.di_container import obtener_repositorio_cita_tratamiento
from casos_de_uso.cita_tratamiento.crear_CitaTratamiento import CrearCitaTratamiento
from casos_de_uso.cita_tratamiento.listar_CitaTratamientos import ListarCitaTratamientos
from casos_de_uso.cita_tratamiento.cancelar_CitaTratamiento import CancelarCitaTratamiento
from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento


router = APIRouter(
    prefix="/citatratamiento",
    tags=["CitaTratamiento"]
)

@router.post("/", response_model=CitaTratamientoRespuesta, status_code=status.HTTP_201_CREATED)
def crear_cita_tratamiento(
    datos: CitaTratamientoCrear,
    repo_cita_tratamiento: RepositorioCitaTratamiento = Depends(obtener_repositorio_cita_tratamiento),
):
    caso_uso = CrearCitaTratamiento(repo_cita_tratamiento)
    cita_tratamiento = caso_uso.ejecutar(
        cita=datos.cita,
        tratamiento=datos.tratamiento,
    )
    return CitaTratamientoRespuesta(
        cita_id=cita_tratamiento.cita.id,
        tratamiento_id=cita_tratamiento.tratamiento.id,
    )


@router.get("/", response_model=list[CitaTratamientoRespuesta])
def listar_citas_tratamientos(repo_cita_tratamiento: RepositorioCitaTratamiento = Depends(obtener_repositorio_cita_tratamiento)):
    caso_uso = ListarCitaTratamientos(repo_cita_tratamiento)
    citas_tratamientos = caso_uso.ejecutar()
    return [
        CitaTratamientoRespuesta(
            cita_id=ct.cita.id,
            tratamiento_id=ct.tratamiento.id,
        )
        for ct in citas_tratamientos
    ]

