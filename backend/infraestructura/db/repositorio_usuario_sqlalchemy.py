# backend/infraestructura/db/repositorio_usuario_sqlalchemy.py
from typing import List, Optional
from sqlalchemy.orm import Session

from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario
from dominio.usuario import Usuario
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import UsuarioORM, RolUsuario


class RepositorioUsuarioSQLAlchemy(RepositorioUsuario):
    """
    Implementación de SQLAlchemy para el repositorio de Usuarios.
    """

    @staticmethod
    def _a_dominio(usuario_orm: UsuarioORM) -> Usuario:
        """Convierte un objeto ORM a una entidad de dominio."""
        return Usuario(
            id=usuario_orm.id,
            username=usuario_orm.username,
            password=usuario_orm.password,
            rol=usuario_orm.rol.value  # Convertimos el Enum a string para el dominio
        )

    def guardar(self, usuario: Usuario) -> None:
        session: Session = SessionLocal()
        try:
            if usuario.id is not None:
                # Actualizar existente
                usuario_orm = session.query(UsuarioORM).filter_by(id=usuario.id).first()
                if not usuario_orm:
                    raise ValueError(f"Usuario con id={usuario.id} no encontrado")
                
                usuario_orm.username = usuario.username
                usuario_orm.password = usuario.password
                usuario_orm.rol = RolUsuario(usuario.rol) # Convertimos string a Enum
            else:
                # Crear nuevo
                usuario_orm = UsuarioORM(
                    username=usuario.username,
                    password=usuario.password,
                    rol=RolUsuario(usuario.rol)
                )
                session.add(usuario_orm)
                session.flush()
                usuario.id = usuario_orm.id
            
            session.commit()
        finally:
            session.close()

    def obtener_por_id(self, id: int) -> Optional[Usuario]:
        session: Session = SessionLocal()
        try:
            usuario_orm = session.query(UsuarioORM).filter_by(id=id).first()
            if not usuario_orm:
                return None
            return self._a_dominio(usuario_orm)
        finally:
            session.close()

    def obtener_por_username(self, username: str) -> Optional[Usuario]:
        session: Session = SessionLocal()
        try:
            usuario_orm = session.query(UsuarioORM).filter_by(username=username).first()
            if not usuario_orm:
                return None
            return self._a_dominio(usuario_orm)
        finally:
            session.close()

    def listar(self) -> List[Usuario]:
        session: Session = SessionLocal()
        try:
            usuarios_orm = session.query(UsuarioORM).all()
            return [self._a_dominio(u) for u in usuarios_orm]
        finally:
            session.close()

    def eliminar(self, id: int) -> None:
        session: Session = SessionLocal()
        try:
            usuario_orm = session.query(UsuarioORM).filter_by(id=id).first()
            if usuario_orm:
                session.delete(usuario_orm)
                session.commit()
        finally:
            session.close()