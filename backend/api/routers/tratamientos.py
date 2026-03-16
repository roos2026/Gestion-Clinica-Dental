from fastapi import APIRouter, HTTPException, status, Depends

from api.schemas.tratamiento import TratamientoCrear, TratamientoRespuesta
from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento
from casos_de_uso.tratamiento.crear_tratamiento import CrearTratamiento
from casos_de_uso.tratamiento.obtener_tratamiento import ObtenerTratamiento
from casos_de_uso.tratamiento.listar_tratamientos import ListarTratamientos
from casos_de_uso.tratamiento.eliminar_tratamiento import EliminarTratamiento
from casos_de_uso.tratamiento.actualizar_tratamiento import ActualizarTratamiento
from infraestructura.di_container import obtener_repositorio_tratamiento
from dominio.excepciones import TratamientoNoEncontradoError, ValorInvalidoError
from api.auth import verificar_token

router = APIRouter(
    prefix="/tratamientos",
    tags=["Tratamientos"],
    dependencies=[Depends(verificar_token)]  # Protege todas las rutas con autenticación JWT
)


@router.post("/", response_model=TratamientoRespuesta)
def crear_tratamiento(datos: TratamientoCrear, repo: RepositorioTratamiento = Depends(obtener_repositorio_tratamiento)):
    caso_uso = CrearTratamiento(repo)

    tratamiento = caso_uso.ejecutar(
        nombre=datos.nombre,
        costo=datos.costo,
        duracion=datos.duracion
    )

    return tratamiento 


@router.get("/", response_model=list[TratamientoRespuesta])
def listar_tratamientos(repo: RepositorioTratamiento = Depends(obtener_repositorio_tratamiento)):
    caso_uso = ListarTratamientos(repo)

    return caso_uso.ejecutar()


@router.get("/{tratamiento_id}", response_model=TratamientoRespuesta)
def obtener_tratamiento(tratamiento_id: int, repo: RepositorioTratamiento = Depends(obtener_repositorio_tratamiento)):
    caso_uso = ObtenerTratamiento(repo)

    tratamiento = caso_uso.ejecutar(tratamiento_id)

    if not tratamiento:
        raise HTTPException(status_code=404, detail="Tratamiento no encontrado")

    return tratamiento


@router.delete(
    "/{tratamiento_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def eliminar_tratamiento(tratamiento_id: int, repo: RepositorioTratamiento = Depends(obtener_repositorio_tratamiento)):
    try:
        caso_eliminar = EliminarTratamiento(repo)
        caso_eliminar.ejecutar(tratamiento_id)
    except TratamientoNoEncontradoError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.put(
    "/{tratamiento_id}",
    response_model=TratamientoRespuesta
)
def actualizar_tratamiento(tratamiento_id: int, datos: TratamientoCrear, repo: RepositorioTratamiento = Depends(obtener_repositorio_tratamiento)):
    caso_actualizar = ActualizarTratamiento(repo)

    try:
        tratamiento = caso_actualizar.ejecutar(
            tratamiento_id=tratamiento_id,
            nombre=datos.nombre,
            costo=datos.costo,
            duracion=datos.duracion
        )

        return tratamiento

    except TratamientoNoEncontradoError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except ValorInvalidoError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
