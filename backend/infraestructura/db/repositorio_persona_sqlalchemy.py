# backend/infraestructura/db/repositorio_persona_sqlalchemy.py
"""SQLAlchemy implementation of the Persona repository.

Provides CRUD operations for the ``Persona`` domain entity defined in
``backend/dominio/persona.py``. The ORM model ``PersonaORM`` lives in
``backend/infraestructura/db/modelos.py`` and already defines unique
constraints for ``email`` and ``documento_numero``.
"""

from typing import List, Optional

from sqlalchemy.orm import Session

# Domain abstractions
from casos_de_uso.persona.repositorio_persona import RepositorioPersona
from dominio.persona import Persona

# SQLAlchemy session and ORM model
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import PersonaORM


class RepositorioPersonaSQLAlchemy(RepositorioPersona):
    """Concrete repository using SQLAlchemy for ``Persona`` objects."""

    # ---------------------------------------------------------------------
    # Helper to convert ORM to domain object
    # ---------------------------------------------------------------------
    @staticmethod
    def _a_dominio(persona_orm: PersonaORM) -> Persona:
        """Map a ``PersonaORM`` instance to a ``Persona`` domain object."""
        return Persona(
            id=persona_orm.id,
            nombre=persona_orm.nombre,
            fecha_nacimiento=persona_orm.fecha_nacimiento,
            genero=persona_orm.genero,
            email=persona_orm.email,
            telefono=persona_orm.telefono,
            direccion=persona_orm.direccion,
            documento_tipo=persona_orm.documento_tipo,
            documento_numero=persona_orm.documento_numero,
        )

    # ---------------------------------------------------------------------
    # CRUD operations
    # ---------------------------------------------------------------------
    def obtener_por_id(self, persona_id: int) -> Optional[Persona]:
        """Return a ``Persona`` by its primary key or ``None`` if not found."""
        session: Session = SessionLocal()
        try:
            persona_orm = (
                session.query(PersonaORM)
                .filter_by(id=persona_id)
                .first()
            )
            if persona_orm is None:
                return None
            return self._a_dominio(persona_orm)
        finally:
            session.close()

    def guardar(self, persona: Persona) -> None:
        """Insert a new ``Persona`` or update an existing one.

        ``persona.id`` is ``None`` for new records. For updates we locate the
        existing ORM row and copy over the mutable fields.
        """
        session: Session = SessionLocal()
        try:
            if persona.id is not None:
                # Update path
                persona_orm = (
                    session.query(PersonaORM)
                    .filter_by(id=persona.id)
                    .first()
                )
                if not persona_orm:
                    raise ValueError(f"Persona con id={persona.id} no encontrada")
                persona_orm.nombre = persona.nombre
                persona_orm.fecha_nacimiento = persona.fecha_nacimiento
                persona_orm.genero = persona.genero
                persona_orm.email = persona.email
                persona_orm.telefono = persona.telefono
                persona_orm.direccion = persona.direccion
                persona_orm.documento_tipo = persona.documento_tipo
                persona_orm.documento_numero = persona.documento_numero
            else:
                # Insert path
                persona_orm = PersonaORM(
                    nombre=persona.nombre,
                    fecha_nacimiento=persona.fecha_nacimiento,
                    genero=persona.genero,
                    email=persona.email,
                    telefono=persona.telefono,
                    direccion=persona.direccion,
                    documento_tipo=persona.documento_tipo,
                    documento_numero=persona.documento_numero,
                )
                session.add(persona_orm)
                session.flush()  # obtain generated PK
                persona.id = persona_orm.id
            session.commit()
        finally:
            session.close()

    def listar(self) -> List[Persona]:
        """Return a list with all ``Persona`` records."""
        session: Session = SessionLocal()
        try:
            personas_orm = session.query(PersonaORM).all()
            return [self._a_dominio(p) for p in personas_orm]
        finally:
            session.close()

    def eliminar(self, persona_id: int) -> None:
        """Delete a ``Persona`` from the database.

        Cascading deletes for related ``Paciente`` or ``Doctor`` rows are handled
        by the ORM relationships defined in ``modelos.py``.
        """
        session: Session = SessionLocal()
        try:
            persona_orm = session.query(PersonaORM).filter_by(id=persona_id).first()
            if persona_orm:
                session.delete(persona_orm)
                session.commit()
        finally:
            session.close()
