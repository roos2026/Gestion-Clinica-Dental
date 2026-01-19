from fastapi import APIRouter, HTTPException, status, Depends

from api.schemas.paciente import PacienteCrear, PacienteRespuesta
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.paciente.crear_paciente import CrearPaciente
from casos_de_uso.paciente.obtener_paciente import ObtenerPaciente
from casos_de_uso.paciente.listar_pacientes import ListarPacientes
from casos_de_uso.paciente.eliminar_paciente import EliminarPaciente
from casos_de_uso.paciente.actualizar_paciente import ActualizarPaciente
from infraestructura.di_container import obtener_repositorio_paciente
from dominio.excepciones import PacienteNoEncontradoError, FechaInvalidaError, ValorInvalidoError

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
        genero=datos.genero,
        email=datos.email,
        telefono=datos.telefono,
        direccion=datos.direccion,
        documento_tipo=datos.documento_tipo,
        documento_numero=datos.documento_numero,
        observaciones=datos.observaciones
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
    try:
        caso_eliminar = EliminarPaciente(repo)
        caso_eliminar.ejecutar(paciente_id)
    except PacienteNoEncontradoError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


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
            genero=datos.genero,
            email=datos.email,
            telefono=datos.telefono,
            direccion=datos.direccion,
            documento_tipo=datos.documento_tipo,
            documento_numero=datos.documento_numero,
            observaciones=datos.observaciones
        )

        return paciente

    except PacienteNoEncontradoError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except (FechaInvalidaError, ValorInvalidoError) as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
