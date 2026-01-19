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

# SQLAlchemy session and ORM models
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import DoctorORM, PersonaORM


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
            # Ensure the persona exists (create a new one)
            persona = doctor.persona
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
            session.flush()  # obtain persona.id

            doctor_orm = DoctorORM(
                persona_id=persona_orm.id,
                especialidad=doctor.especialidad,
                licencia_medica=doctor.licencia_medica,
                fecha_ingreso=doctor.fecha_ingreso,
            )
            session.add(doctor_orm)
            session.flush()
            doctor.id = doctor_orm.id
            # also propagate the generated persona id back to the domain object
            doctor.persona.id = persona_orm.id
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
        """Delete a doctor (and its associated persona) from the database.
        """
        session: Session = SessionLocal()
        try:
            doctor_orm = session.query(DoctorORM).filter_by(id=doctor_id).first()
            if doctor_orm:
                # Delete the doctor row first; the persona row can be removed
                # afterwards if it is not referenced elsewhere (e.g., by a
                # Paciente). For simplicity we cascade delete the persona.
                persona_orm = doctor_orm.persona
                session.delete(doctor_orm)
                # Check if the persona is referenced by any other role
                other_doctor = (
                    session.query(DoctorORM)
                    .filter(DoctorORM.persona_id == persona_orm.id)
                    .first()
                )
                other_patient = (
                    session.query(PacienteORM)
                    .filter(PacienteORM.persona_id == persona_orm.id)
                    .first()
                )
                if not other_doctor and not other_patient:
                    session.delete(persona_orm)
                session.commit()
        finally:
            session.close()
