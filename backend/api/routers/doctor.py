from fastapi import APIRouter, HTTPException, status, Depends

from api.schemas.doctor import DoctorCrear, DoctorRespuesta
from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from casos_de_uso.doctor.crear_doctor import CrearDoctor
from casos_de_uso.doctor.obtener_doctor import ObtenerDoctor
from casos_de_uso.doctor.listar_doctores import ListarDoctores
from casos_de_uso.doctor.eliminar_doctor import EliminarDoctor
from casos_de_uso.doctor.actualizar_doctor import ActualizarDoctor
from infraestructura.di_container import obtener_repositorio_doctor
from dominio.excepciones import DoctorNoEncontradoError, FechaInvalidaError, ValorInvalidoError

router = APIRouter(
    prefix="/doctores",
    tags=["Doctores"]
)


@router.post("/", response_model=DoctorRespuesta)
def crear_doctor(datos: DoctorCrear, repo: RepositorioDoctor = Depends(obtener_repositorio_doctor)):
    caso_uso = CrearDoctor(repo)

    doctor = caso_uso.ejecutar(
        nombre=datos.nombre,
        fecha_nacimiento=datos.fecha_nacimiento,
        genero=datos.genero,
        email=datos.email,
        telefono=datos.telefono,
        direccion=datos.direccion,
        documento_tipo=datos.documento_tipo,
        documento_numero=datos.documento_numero,
        especialidad=datos.especialidad,
        licencia_medica=datos.licencia_medica,
        fecha_ingreso=datos.fecha_ingreso
    )

    return doctor

@router.get("/", response_model=list[DoctorRespuesta])
def listar_doctores(repo: RepositorioDoctor = Depends(obtener_repositorio_doctor)):
    caso_uso = ListarDoctores(repo)

    return caso_uso.ejecutar()


@router.get("/{doctor_id}", response_model=DoctorRespuesta)
def obtener_doctor(doctor_id: int, repo: RepositorioDoctor = Depends(obtener_repositorio_doctor)):
    caso_uso = ObtenerDoctor(repo)

    doctor = caso_uso.ejecutar(doctor_id)

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor no encontrado")

    return doctor


@router.delete(
    "/{doctor_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def eliminar_doctor(doctor_id: int, repo: RepositorioDoctor = Depends(obtener_repositorio_doctor)):
    try:
        caso_eliminar = EliminarDoctor(repo)
        caso_eliminar.ejecutar(doctor_id)
    except DoctorNoEncontradoError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.put(
    "/{doctor_id}",
    response_model=DoctorRespuesta
)
def actualizar_doctor(doctor_id: int, datos: DoctorCrear, repo: RepositorioDoctor = Depends(obtener_repositorio_doctor)):
    caso_actualizar = ActualizarDoctor(repo)

    try:
        doctor = caso_actualizar.ejecutar(
            doctor_id=doctor_id,
            nombre=datos.nombre,
            fecha_nacimiento=datos.fecha_nacimiento,
            genero=datos.genero,
            email=datos.email,
            telefono=datos.telefono,
            direccion=datos.direccion,
            documento_tipo=datos.documento_tipo,
            documento_numero=datos.documento_numero,
            especialidad=datos.especialidad,
            licencia_medica=datos.licencia_medica,
            fecha_ingreso=datos.fecha_ingreso
        )

        return doctor
    except DoctorNoEncontradoError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except (FechaInvalidaError, ValorInvalidoError) as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
