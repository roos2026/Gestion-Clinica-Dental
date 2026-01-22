from typing import List, Optional
from sqlalchemy.orm import Session, joinedload

from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento
from dominio.cita_tratamiento import CitaTratamiento
from dominio.tratamiento import Tratamiento
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import (
    cita_tratamientoORM,
    CitaORM,
    TratamientoORM,
)
from infraestructura.db.repositorio_cita_sqlalchemy import RepositorioCitaSQLAlchemy
from infraestructura.db.repositorio_tratamiento_sqlalchemy import RepositorioTratamientoSQLAlchemy


class RepositorioCitaTratamientoSQLAlchemy(RepositorioCitaTratamiento):

    @staticmethod
    def _a_dominio(orm: cita_tratamientoORM) -> CitaTratamiento:
        """Convert a cita_tratamientoORM instance into a CitaTratamiento domain object."""
        cita = RepositorioCitaSQLAlchemy._a_dominio(orm.cita)
        tratamiento = Tratamiento(
            id=orm.tratamiento.id,
            nombre=orm.tratamiento.nombre,
            duracion=orm.tratamiento.duracion,
            costo=orm.tratamiento.costo
        )
        return CitaTratamiento(
            id=orm.id,
            cita=cita,
            tratamiento=tratamiento
        )

    def guardar(self, citatratamiento: CitaTratamiento) -> None:
        """Insert a new CitaTratamiento relationship."""
        session: Session = SessionLocal()
        try:
            orm = cita_tratamientoORM(
                cita_id=citatratamiento.cita.id,
                tratamiento_id=citatratamiento.tratamiento.id
            )
            session.add(orm)
            session.flush()
            citatratamiento.id = orm.id
            session.commit()
        finally:
            session.close()

    def obtener_por_id(self, id: int) -> Optional[CitaTratamiento]:
        """Retrieve a single CitaTratamiento by its primary key."""
        session: Session = SessionLocal()
        try:
            orm = (
                session.query(cita_tratamientoORM)
                .options(
                    joinedload(cita_tratamientoORM.cita),
                    joinedload(cita_tratamientoORM.tratamiento),
                )
                .filter_by(id=id)
                .first()
            )
            if orm is None:
                return None
            return self._a_dominio(orm)
        finally:
            session.close()

    def listar(self) -> List[CitaTratamiento]:
        """Return all cita-tratamiento relationships."""
        session: Session = SessionLocal()
        try:
            orms = (
                session.query(cita_tratamientoORM)
                .options(
                    joinedload(cita_tratamientoORM.cita),
                    joinedload(cita_tratamientoORM.tratamiento),
                )
                .all()
            )
            return [self._a_dominio(c) for c in orms]
        finally:
            session.close()

    def eliminar(self, id: int) -> None:
        """Delete a cita-tratamiento relationship from the database."""
        session: Session = SessionLocal()
        try:
            orm = session.query(cita_tratamientoORM).filter_by(id=id).first()
            if orm:
                session.delete(orm)
                session.commit()
        finally:
            session.close()

    def obtener_citas(self, cita_id: int) -> list[CitaTratamiento]:
        session: Session = SessionLocal()
        try:
            orms = session.query(cita_tratamientoORM).filter_by(cita_id=cita_id).all()
            return [self._a_dominio(orm) for orm in orms]
        finally:
            session.close()

    def obtener_tratamientos(self, tratamiento_id: int) -> list[CitaTratamiento]:
        session: Session = SessionLocal()
        try:
            orms = session.query(cita_tratamientoORM).filter_by(tratamiento_id=tratamiento_id).all()
            return [self._a_dominio(orm) for orm in orms]
        finally:
            session.close()
