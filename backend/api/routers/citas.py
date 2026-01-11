from fastapi import APIRouter, HTTPException, status, Depends
from api.schemas.cita import CitaCrear, CitaRespuesta
from casos_de_uso.cita.crear_cita import CrearCita
from casos_de_uso.cita.listar_citas import ListarCitas
from casos_de_uso.cita.cancelar_cita import CancelarCita
from casos_de_uso.cita.actualizar_cita import ActualizarCita
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado
from infraestructura.di_container import (
    obtener_repositorio_cita,
    obtener_repositorio_paciente,
    obtener_repositorio_empleado
)
from dominio.excepciones import (
    PacienteNoEncontradoError,
    EmpleadoNoEncontradoError,
    CitaEnPasadoError,
    CitaSolapadaError,
    CitaNoEncontradaError
)

router = APIRouter(
    prefix="/citas",
    tags=["Citas"]
)

@router.post("/", response_model=CitaRespuesta, status_code=status.HTTP_201_CREATED)
def crear_cita(
    datos: CitaCrear,
    repo_cita: RepositorioCita = Depends(obtener_repositorio_cita),
    repo_paciente: RepositorioPaciente = Depends(obtener_repositorio_paciente),
    repo_empleado: RepositorioEmpleado = Depends(obtener_repositorio_empleado),
):
    try:
        caso_uso = CrearCita(repo_cita, repo_paciente, repo_empleado)
        cita = caso_uso.ejecutar(
            fecha_inicio=datos.fecha_inicio,
            paciente_id=datos.paciente_id,
            empleado_id=datos.empleado_id,
        )
        return CitaRespuesta(
            id=cita.id,
            fecha_inicio=cita.fecha_inicio,
            paciente_id=cita.paciente.id,
            empleado_id=cita.empleado.id,
            estado=cita.estado,
        )
    except (PacienteNoEncontradoError, EmpleadoNoEncontradoError) as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except (CitaEnPasadoError, CitaSolapadaError) as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=list[CitaRespuesta])
def listar_citas(repo_cita: RepositorioCita = Depends(obtener_repositorio_cita)):
    caso_uso = ListarCitas(repo_cita)
    citas = caso_uso.ejecutar()
    return [
        CitaRespuesta(
            id=c.id,
            fecha_inicio=c.fecha_inicio,
            paciente_id=c.paciente.id,
            empleado_id=c.empleado.id,
            estado=c.estado,
        )
        for c in citas
    ]

@router.delete("/{cita_id}", status_code=status.HTTP_204_NO_CONTENT)
def cancelar_cita(cita_id: int, repo_cita: RepositorioCita = Depends(obtener_repositorio_cita)):
    try:
        caso_uso = CancelarCita(repo_cita)
        caso_uso.ejecutar(cita_id)
    except CitaNoEncontradaError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

class CitaActualizar(CitaCrear):
    estado: str | None = None

@router.put("/{cita_id}", response_model=CitaRespuesta)
def actualizar_cita(
    cita_id: int,
    datos: CitaActualizar,
    repo_cita: RepositorioCita = Depends(obtener_repositorio_cita),
    repo_paciente: RepositorioPaciente = Depends(obtener_repositorio_paciente),
    repo_empleado: RepositorioEmpleado = Depends(obtener_repositorio_empleado),
):
    try:
        caso_uso = ActualizarCita(repo_cita, repo_paciente, repo_empleado)
        cita = caso_uso.ejecutar(
            id=cita_id,
            fecha_inicio=datos.fecha_inicio,
            paciente_id=datos.paciente_id,
            empleado_id=datos.empleado_id,
            estado=datos.estado,
        )
        return CitaRespuesta(
            id=cita.id,
            fecha_inicio=cita.fecha_inicio,
            paciente_id=cita.paciente.id,
            empleado_id=cita.empleado.id,
            estado=cita.estado,
        )
    except (CitaNoEncontradaError, PacienteNoEncontradoError, EmpleadoNoEncontradoError) as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))