# backend/infraestructura/db/repositorio_doctor_sqlalchemy.py
"""SQLAlchemy implementation of the Doctor repository.

Implements the abstract interface defined in ``backend/casos_de_uso/doctor/repositorio_doctor.py``.
The domain entity ``Doctor`` contains a reference to a ``Persona`` instance. In the
database we store the shared ``Persona`` data in the ``personas`` table and the
specific doctor data in the ``doctores`` table, linked via ``persona_id``.
"""

from typing import List, Optional

from sqlalchemy.orm import Session

# Domain abstractions
from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from dominio.doctor import Doctor
from dominio.persona import Persona

# SQLAlchemy session and ORM models
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import DoctorORM, PersonaORM, PacienteORM, CitaORM


class RepositorioDoctorSQLAlchemy(RepositorioDoctor):
    """Concrete repository using SQLAlchemy.

    The methods perform the usual CRUD operations while keeping the ``Persona``
    relationship consistent. When creating a new ``Doctor`` we first ensure the
    underlying ``Persona`` row exists (or create it) and then link the doctor
    record to that persona.
    """

    # ---------------------------------------------------------------------
    # Helper to convert ORM objects to domain objects
    # ---------------------------------------------------------------------
    @staticmethod
    def _a_dominio(doctor_orm: DoctorORM) -> Doctor:
        """Map a ``DoctorORM`` (with eager‑loaded ``persona``) to a ``Doctor``.
        """
        # ``doctor_orm.persona`` is a ``PersonaORM`` instance; the domain
        # ``Doctor`` expects a ``Persona`` object, which we can reuse because the
        # domain class simply stores the attributes.
        return Doctor(
            id=doctor_orm.id,
            persona=doctor_orm.persona,
            especialidad=doctor_orm.especialidad,
            licencia_medica=doctor_orm.licencia_medica,
            fecha_ingreso=doctor_orm.fecha_ingreso,
        )

    # ---------------------------------------------------------------------
    # CRUD operations
    # ---------------------------------------------------------------------
    def guardar(self, doctor: Doctor) -> None:
        """Insert or update a ``Doctor``.

        If ``doctor.id`` is ``None`` we create both the ``Persona`` row (if it
        does not already exist) and the ``Doctor`` row. Otherwise we update the
        existing records.
        """
        session: Session = SessionLocal()
        try:
            if doctor.id is not None:
                # Update existing doctor
                doctor_orm = (
                    session.query(DoctorORM)
                    .filter_by(id=doctor.id)
                    .first()
                )
                if not doctor_orm:
                    raise ValueError(f"Doctor con id={doctor.id} no encontrado")
                # Update the linked persona fields
                persona_orm = doctor_orm.persona
                persona = doctor.persona
                persona_orm.nombre = persona.nombre
                persona_orm.fecha_nacimiento = persona.fecha_nacimiento
                persona_orm.genero = persona.genero
                persona_orm.email = persona.email
                persona_orm.telefono = persona.telefono
                persona_orm.direccion = persona.direccion
                persona_orm.documento_tipo = persona.documento_tipo
                persona_orm.documento_numero = persona.documento_numero

                # Update doctor‑specific fields
                doctor_orm.especialidad = doctor.especialidad
                doctor_orm.licencia_medica = doctor.licencia_medica
                doctor_orm.fecha_ingreso = doctor.fecha_ingreso
                session.commit()
                return

            # ---- Insert path ------------------------------------------------
            # Validar que existe la persona (usando doctor.persona.id o doctor.persona_id según tu dominio)
            # Asumimos que el objeto Doctor tiene acceso al ID de la persona
            persona_id = doctor.persona.id if doctor.persona else getattr(doctor, 'persona_id', None)
            persona_existente = session.query(PersonaORM).filter_by(id=persona_id).first()
            if not persona_existente:
                raise ValueError(f"Persona con id={persona_id} no encontrada")

            doctor_orm = DoctorORM(
                persona_id=persona_id,
                especialidad=doctor.especialidad,
                licencia_medica=doctor.licencia_medica,
                fecha_ingreso=doctor.fecha_ingreso,
            )
            session.add(doctor_orm)
            session.flush()
            doctor.id = doctor_orm.id

            # Hidratar persona para la respuesta de la API
            doctor.persona = Persona(
                id=persona_existente.id,
                nombre=persona_existente.nombre,
                fecha_nacimiento=persona_existente.fecha_nacimiento,
                genero=persona_existente.genero,
                email=persona_existente.email,
                telefono=persona_existente.telefono,
                direccion=persona_existente.direccion,
                documento_tipo=persona_existente.documento_tipo,
                documento_numero=persona_existente.documento_numero
            )

            session.commit()
        finally:
            session.close()

    def obtener_por_id(self, doctor_id: int) -> Optional[Doctor]:
        """Retrieve a ``Doctor`` by its primary key.
        """
        session: Session = SessionLocal()
        try:
            doctor_orm = (
                session.query(DoctorORM)
                .options(
                    # eager‑load the related persona
                    # ``joinedload`` is imported from sqlalchemy.orm if needed
                )
                .filter_by(id=doctor_id)
                .first()
            )
            if doctor_orm is None:
                return None
            # Ensure the persona relationship is loaded (SQLAlchemy does it lazily
            # but accessing the attribute forces a load)
            _ = doctor_orm.persona
            return self._a_dominio(doctor_orm)
        finally:
            session.close()

    def listar(self) -> List[Doctor]:
        """Return all doctors in the system.
        """
        session: Session = SessionLocal()
        try:
            doctors_orm = session.query(DoctorORM).all()
            # Force loading of personas for each doctor
            for d in doctors_orm:
                _ = d.persona
            return [self._a_dominio(d) for d in doctors_orm]
        finally:
            session.close()

    def eliminar(self, doctor_id: int) -> None:
        """Delete a doctor from the database. The associated persona is preserved.
        """
        session: Session = SessionLocal()
        try:
            doctor_orm = session.query(DoctorORM).filter_by(id=doctor_id).first()
            if doctor_orm:
                # Eliminar citas asociadas antes de eliminar el doctor
                # para evitar error de integridad (doctor_id NOT NULL)
                session.query(CitaORM).filter_by(doctor_id=doctor_id).delete()
                session.delete(doctor_orm)
                session.commit()
        finally:
            session.close()
