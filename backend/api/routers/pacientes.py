from fastapi import APIRouter, HTTPException, status, Depends

from api.schemas.paciente import PacienteCrear, PacienteRespuesta
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.paciente.crear_paciente import CrearPaciente
from casos_de_uso.paciente.obtener_paciente import ObtenerPaciente
from casos_de_uso.paciente.listar_pacientes import ListarPacientes
from casos_de_uso.paciente.eliminar_paciente import EliminarPaciente
from casos_de_uso.paciente.actualizar_paciente import ActualizarPaciente
from infraestructura.di_container import obtener_repositorio_paciente

router = APIRouter(
    prefix="/pacientes",
    tags=["Pacientes"]
)


@router.post("/", response_model=PacienteRespuesta)
def crear_paciente(datos: PacienteCrear, repo: RepositorioPaciente = Depends(obtener_repositorio_paciente)):
    caso_uso = CrearPaciente(repo)

    paciente = caso_uso.ejecutar(
        nombre=datos.nombre,
        fecha_nacimiento=datos.fecha_nacimiento,
        telefono=datos.telefono
    )

    return paciente


@router.get("/", response_model=list[PacienteRespuesta])
def listar_pacientes(repo: RepositorioPaciente = Depends(obtener_repositorio_paciente)):
    caso_uso = ListarPacientes(repo)

    return caso_uso.ejecutar()


@router.get("/{paciente_id}", response_model=PacienteRespuesta)
def obtener_paciente(paciente_id: int, repo: RepositorioPaciente = Depends(obtener_repositorio_paciente)):
    caso_uso = ObtenerPaciente(repo)

    paciente = caso_uso.ejecutar(paciente_id)

    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")

    return paciente


@router.delete(
    "/{paciente_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def eliminar_paciente(paciente_id: int, repo: RepositorioPaciente = Depends(obtener_repositorio_paciente)):
    caso_obtener = ObtenerPaciente(repo)
    paciente = caso_obtener.ejecutar(paciente_id)

    if not paciente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Paciente no encontrado")

    caso_eliminar = EliminarPaciente(repo)
    caso_eliminar.ejecutar(paciente_id)


@router.put(
    "/{paciente_id}",
    response_model=PacienteRespuesta
)
def actualizar_paciente(paciente_id: int, datos: PacienteCrear, repo: RepositorioPaciente = Depends(obtener_repositorio_paciente)):
    caso_actualizar = ActualizarPaciente(repo)

    try:
        paciente = caso_actualizar.ejecutar(
            paciente_id=paciente_id,
            nombre=datos.nombre,
            fecha_nacimiento=datos.fecha_nacimiento,
            telefono=datos.telefono
        )

        return paciente

    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
