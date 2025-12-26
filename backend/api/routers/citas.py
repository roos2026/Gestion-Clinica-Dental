from fastapi import APIRouter, HTTPException, status, Depends

from api.schemas.cita import CitaCrear, CitaRespuesta
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.cita.crear_cita import CrearCita
from casos_de_uso.cita.listar_citas import ListarCitas
from casos_de_uso.cita.cancelar_cita import CancelarCita
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado
from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento

from infraestructura.di_container import (
    obtener_repositorio_cita,
    obtener_repositorio_paciente,
    obtener_repositorio_empleado,
    obtener_repositorio_tratamiento
)

router = APIRouter(
    prefix="/citas",
    tags=["Citas"]
)

@router.post(
    "/",
    response_model=CitaRespuesta,
    status_code=status.HTTP_201_CREATED
)
def crear_cita(
    datos: CitaCrear,
    repo_cita: RepositorioCita = Depends(obtener_repositorio_cita),
    repo_paciente: RepositorioPaciente = Depends(obtener_repositorio_paciente),
    repo_empleado: RepositorioEmpleado = Depends(obtener_repositorio_empleado),
    repo_tratamiento: RepositorioTratamiento = Depends(obtener_repositorio_tratamiento)
):
    try:
        caso_uso = CrearCita(
            repo_cita=repo_cita,
            repo_paciente=repo_paciente,
            repo_empleado=repo_empleado,
            repo_tratamiento=repo_tratamiento,
        )

        cita = caso_uso.ejecutar(
            fecha_inicio=datos.fecha_inicio,
            paciente_id=datos.paciente_id,
            doctor_id=datos.doctor_id,
            tratamientos_ids=datos.tratamientos_ids
        )

        return cita

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.get(
    "/",
    response_model=list[CitaRespuesta]
)
def listar_citas(repo_cita: RepositorioCita = Depends(obtener_repositorio_cita)):
    caso_uso = ListarCitas(repositorio=repo_cita)
    return caso_uso.ejecutar()

@router.delete(
    "/{cita_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def cancelar_cita(cita_id: int, repo_cita: RepositorioCita = Depends(obtener_repositorio_cita)):
    try:
        caso_uso = CancelarCita(repositorio=repo_cita)
        caso_uso.ejecutar(cita_id)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
