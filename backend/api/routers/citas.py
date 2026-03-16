from fastapi import APIRouter, HTTPException, status, Depends
from api.schemas.cita import CitaCrear, CitaRespuesta
from casos_de_uso.cita.crear_cita import CrearCita
from casos_de_uso.cita.listar_citas import ListarCitas
from casos_de_uso.cita.eliminar_cita import EliminarCita
from casos_de_uso.cita.actualizar_cita import ActualizarCita
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from infraestructura.di_container import (
    obtener_repositorio_cita,
    obtener_repositorio_paciente,
    obtener_repositorio_doctor
)
from dominio.excepciones import (
    PacienteNoEncontradoError,
    DoctorNoEncontradoError,
    CitaEnPasadoError,
    CitaSolapadaError,
    CitaNoEncontradaError
)
from api.auth import verificar_token

router = APIRouter(
    prefix="/citas",
    tags=["Citas"],
    dependencies=[Depends(verificar_token)]  # Protege todas las rutas con autenticación JWT
)

@router.post("/", response_model=CitaRespuesta, status_code=status.HTTP_201_CREATED)
def crear_cita(
    datos: CitaCrear,
    repo_cita: RepositorioCita = Depends(obtener_repositorio_cita),
    repo_paciente: RepositorioPaciente = Depends(obtener_repositorio_paciente),
    repo_doctor: RepositorioDoctor = Depends(obtener_repositorio_doctor),
):
    try:
        caso_uso = CrearCita(repo_cita, repo_paciente, repo_doctor)
        cita = caso_uso.ejecutar(
            fecha_hora=datos.fecha_hora,
            paciente_id=datos.paciente_id,
            doctor_id=datos.doctor_id,
            motivo_consulta=datos.motivo_consulta,
            diagnostico=datos.diagnostico
        )
        return CitaRespuesta(
            id=cita.id,
            fecha_hora=cita.fecha_hora,
            paciente_id=cita.paciente.id,
            doctor_id=cita.doctor.id,
            motivo_consulta=cita.motivo_consulta,
            diagnostico=cita.diagnostico
        )
    except (PacienteNoEncontradoError, DoctorNoEncontradoError) as e:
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
            fecha_hora=c.fecha_hora,
            paciente_id=c.paciente.id,
            doctor_id=c.doctor.id,
            motivo_consulta=c.motivo_consulta,
            diagnostico=c.diagnostico
        )
        for c in citas
    ]

@router.delete("/{cita_id}", status_code=status.HTTP_204_NO_CONTENT)
def cancelar_cita(cita_id: int, repo_cita: RepositorioCita = Depends(obtener_repositorio_cita)):
    try:
        caso_uso = EliminarCita(repo_cita)
        caso_uso.ejecutar(cita_id)
    except CitaNoEncontradaError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

class CitaActualizar(CitaCrear):
    pass

@router.put("/{cita_id}", response_model=CitaRespuesta)
def actualizar_cita(
    cita_id: int,
    datos: CitaActualizar,
    repo_cita: RepositorioCita = Depends(obtener_repositorio_cita),
    repo_paciente: RepositorioPaciente = Depends(obtener_repositorio_paciente),
    repo_doctor: RepositorioDoctor = Depends(obtener_repositorio_doctor),
):
    try:
        caso_uso = ActualizarCita(repo_cita, repo_paciente, repo_doctor)
        # El caso de uso actualizar_cita no devuelve la cita, pero podemos recuperarla o modificar el caso de uso.
        # Asumiremos que el caso de uso actualiza el objeto en base de datos.
        caso_uso.ejecutar(
            id=cita_id,
            fecha_hora=datos.fecha_hora,
            paciente_id=datos.paciente_id,
            doctor_id=datos.doctor_id,
            motivo_consulta=datos.motivo_consulta,
            diagnostico=datos.diagnostico
        )
        
        # Recuperamos la cita actualizada para devolverla
        cita_actualizada = repo_cita.obtener_por_id(cita_id)
        return CitaRespuesta(
            id=cita_actualizada.id,
            fecha_hora=cita_actualizada.fecha_hora,
            paciente_id=cita_actualizada.paciente.id,
            doctor_id=cita_actualizada.doctor.id,
            motivo_consulta=cita_actualizada.motivo_consulta,
            diagnostico=cita_actualizada.diagnostico
        )

    except (CitaNoEncontradaError, PacienteNoEncontradoError, DoctorNoEncontradoError) as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))