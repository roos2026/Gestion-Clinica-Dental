from fastapi import APIRouter, HTTPException, status, Depends

from api.schemas.empleado import EmpleadoCrear, EmpleadoRespuesta
from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado
from casos_de_uso.empleado.crear_empleado import CrearEmpleado
from casos_de_uso.empleado.obtener_empleado import ObtenerEmpleado
from casos_de_uso.empleado.listar_empleados import ListarEmpleados
from casos_de_uso.empleado.eliminar_empleado import EliminarEmpleado
from casos_de_uso.empleado.actualizar_empleado import ActualizarEmpleado
from infraestructura.di_container import obtener_repositorio_empleado

router = APIRouter(
    prefix="/empleados",
    tags=["Empleados"]
)


@router.post("/", response_model=EmpleadoRespuesta)
def crear_empleado(datos: EmpleadoCrear, repo: RepositorioEmpleado = Depends(obtener_repositorio_empleado)):
    caso_uso = CrearEmpleado(repo)

    empleado = caso_uso.ejecutar(
        nombre=datos.nombre,
        rol=datos.rol,
        salario=datos.salario,
        telefono=datos.telefono
    )
    

    return empleado

@router.get("/", response_model=list[EmpleadoRespuesta])
def listar_empleados(repo: RepositorioEmpleado = Depends(obtener_repositorio_empleado)):
    caso_uso = ListarEmpleados(repo)

    return caso_uso.ejecutar()


@router.get("/{empleado_id}", response_model=EmpleadoRespuesta)
def obtener_empleado(empleado_id: int, repo: RepositorioEmpleado = Depends(obtener_repositorio_empleado)):
    caso_uso = ObtenerEmpleado(repo)

    empleado = caso_uso.ejecutar(empleado_id)

    if not empleado:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")

    return empleado


@router.delete(
    "/{empleado_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def eliminar_empleado(empleado_id: int, repo: RepositorioEmpleado = Depends(obtener_repositorio_empleado)):
    caso_obtener = ObtenerEmpleado(repo)
    empleado = caso_obtener.ejecutar(empleado_id)
    if not empleado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Empleado no encontrado")

    caso_eliminar = EliminarEmpleado(repo)
    caso_eliminar.ejecutar(empleado_id)

@router.put(
    "/{empleado_id}",
    response_model=EmpleadoRespuesta
)
def actualizar_empleado(empleado_id: int, datos: EmpleadoCrear, repo: RepositorioEmpleado = Depends(obtener_repositorio_empleado)):
    caso_actualizar = ActualizarEmpleado(repo)

    try:
        empleado = caso_actualizar.ejecutar(
            empleado_id=empleado_id,
            nombre=datos.nombre,
            rol=datos.rol,
            salario=datos.salario,
            telefono=datos.telefono
        )

        return empleado
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
