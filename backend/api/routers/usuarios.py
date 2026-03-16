from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from pydantic import BaseModel
from api.auth import crear_token
from api.schemas.usuario import UsuarioCrear, UsuarioRespuesta
from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario
from casos_de_uso.usuario.crear_usuario import CrearUsuario
from casos_de_uso.usuario.obtener_usuario import ObtenerUsuario
from casos_de_uso.usuario.listar_usuarios import ListarUsuarios
from casos_de_uso.usuario.eliminar_usuario import EliminarUsuario
from casos_de_uso.usuario.actualizar_usuario import ActualizarUsuario
from casos_de_uso.usuario.autenticar_usuario import AutenticarUsuario
from infraestructura.di_container import obtener_repositorio_usuario
from dominio.excepciones import UsuarioYaExisteError, UsuarioNoEncontradoError, CredencialesInvalidasError
from api.schemas.token import TokenRespuesta
router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)

class UsuarioLogin(BaseModel):
    username: str
    password: str

@router.post("/login", response_model=TokenRespuesta)
def login(datos: UsuarioLogin, repo: RepositorioUsuario = Depends(obtener_repositorio_usuario)):
    caso_uso = AutenticarUsuario(repo)
    try:
        usuario = caso_uso.ejecutar(datos.username, datos.password)

        token = crear_token({"sub": str(usuario.id),"rol": usuario.rol})

        return {
            "access_token": token,
            "token_type": "bearer"
        }
    except CredencialesInvalidasError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))

@router.post("/", response_model=UsuarioRespuesta, status_code=status.HTTP_201_CREATED)
def crear_usuario(datos: UsuarioCrear, repo: RepositorioUsuario = Depends(obtener_repositorio_usuario)):
    caso_uso = CrearUsuario(repo)
    try:
        usuario = caso_uso.ejecutar(
            username=datos.username,
            password=datos.password,
            rol=datos.rol
        )
        return usuario
    except UsuarioYaExisteError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[UsuarioRespuesta])
def listar_usuarios(repo: RepositorioUsuario = Depends(obtener_repositorio_usuario)):
    caso_uso = ListarUsuarios(repo)
    return caso_uso.ejecutar()

@router.get("/{usuario_id}", response_model=UsuarioRespuesta)
def obtener_usuario(usuario_id: int, repo: RepositorioUsuario = Depends(obtener_repositorio_usuario)):
    caso_uso = ObtenerUsuario(repo)
    usuario = caso_uso.ejecutar(usuario_id)
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return usuario

@router.put("/{usuario_id}", response_model=UsuarioRespuesta)
def actualizar_usuario(usuario_id: int, datos: UsuarioCrear, repo: RepositorioUsuario = Depends(obtener_repositorio_usuario)):
    caso_uso = ActualizarUsuario(repo)
    try:
        usuario = caso_uso.ejecutar(
            id=usuario_id,
            username=datos.username,
            password=datos.password,
            rol=datos.rol
        )
        return usuario
    except UsuarioNoEncontradoError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except UsuarioYaExisteError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_usuario(usuario_id: int, repo: RepositorioUsuario = Depends(obtener_repositorio_usuario)):
    caso_uso = EliminarUsuario(repo)
    try:
        caso_uso.ejecutar(usuario_id)
    except UsuarioNoEncontradoError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))