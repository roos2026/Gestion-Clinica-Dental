# backend/infraestructura/db/repositorio_cita_sqlalchemy.py
from datetime import datetime
from typing import List, Optional

from sqlalchemy.orm import joinedload

# Domain interface (you already have this in casos_de_uso.cita.repositorio_cita)
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from dominio.cita import Cita

# SQLAlchemy session and ORM models
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import (
    CitaORM,
    PacienteORM,
    DoctorORM,
)


class RepositorioCitaTratamientoSQLAlchemy(RepositorioCita):
    """
    SQLAlchemy implementation of the Cita repository.

    It stores and retrieves `[Cita](cci:2://file:///c:/Users/User/Desktop/gestion_clinica/backend/dominio/cita.py:6:0-20:84)` domain objects, handling the
    relationships with `[Paciente](cci:2://file:///c:/Users/User/Desktop/gestion_clinica/backend/dominio/paciente.py:4:0-20:72)` and `[Doctor](cci:2://file:///c:/Users/User/Desktop/gestion_clinica/backend/dominio/doctor.py:3:0-18:71)` (both of which are
    represented by a `[Persona](cci:2://file:///c:/Users/User/Desktop/gestion_clinica/backend/dominio/persona.py:2:0-19:74)` row in the DB).
    """

    # --------------------------------------------------------------------- #
    # Helper: convert an ORM object to the domain entity
    # --------------------------------------------------------------------- #
    @staticmethod
    def _a_dominio(cita_orm: CitaORM) -> Cita:
        """
        Convert a `[CitaORM](cci:2://file:///c:/Users/User/Desktop/gestion_clinica/backend/infraestructura/db/modelos.py:70:0-82:77)` instance (with eager‑loaded relationships)
        into a `[Cita](cci:2://file:///c:/Users/User/Desktop/gestion_clinica/backend/dominio/cita.py:6:0-20:84)` domain object.
        """
        # The ORM already has ``paciente`` and ``doctor`` objects loaded
        # (thanks to ``joinedload`` in the queries below).  We can pass
        # those objects directly to the domain constructor because the
        # domain classes expect the same shape.
        return Cita(
            id=cita_orm.id,
            paciente=cita_orm.paciente,
            doctor=cita_orm.doctor,
            fecha_hora=cita_orm.fecha_hora,
            motivo_consulta=cita_orm.motivo_consulta,
            diagnostico=cita_orm.diagnostico or "",
        )

    # --------------------------------------------------------------------- #
    # CRUD operations
    # --------------------------------------------------------------------- #
    def guardar(self, cita: Cita) -> None:
        """
        Insert a new `[Cita](cci:2://file:///c:/Users/User/Desktop/gestion_clinica/backend/dominio/cita.py:6:0-20:84)` or update an existing one.
        """
        session = SessionLocal()
        try:
            if cita.id is not None:
                # Update path
                cita_orm = (
                    session.query(CitaORM)
                    .filter_by(id=cita.id)
                    .first()
                )
                if not cita_orm:
                    raise ValueError(f"Cita con id={cita.id} no encontrada")
                cita_orm.fecha_hora = cita.fecha_hora
                cita_orm.paciente_id = cita.paciente.id
                cita_orm.doctor_id = cita.doctor.id
                cita_orm.motivo_consulta = cita.motivo_consulta
                cita_orm.diagnostico = cita.diagnostico
            else:
                # Insert path
                cita_orm = CitaORM(
                    fecha_hora=cita.fecha_hora,
                    paciente_id=cita.paciente.id,
                    doctor_id=cita.doctor.id,
                    motivo_consulta=cita.motivo_consulta,
                    diagnostico=cita.diagnostico,
                )
                session.add(cita_orm)
                session.flush()  # obtain generated PK
                cita.id = cita_orm.id
            session.commit()
        finally:
            session.close()

    def obtener_por_id(self, cita_id: int) -> Optional[Cita]:
        """
        Retrieve a single `[Cita](cci:2://file:///c:/Users/User/Desktop/gestion_clinica/backend/dominio/cita.py:6:0-20:84)` by its primary key.
        """
        session = SessionLocal()
        try:
            cita_orm = (
                session.query(CitaORM)
                .options(
                    joinedload(CitaORM.paciente),
                    joinedload(CitaORM.doctor),
                )
                .filter_by(id=cita_id)
                .first()
            )
            if cita_orm is None:
                return None
            return self._a_dominio(cita_orm)
        finally:
            session.close()

    def listar(self) -> List[Cita]:
        """
        Return all citas in the system.
        """
        session = SessionLocal()
        try:
            citas_orm = (
                session.query(CitaORM)
                .options(
                    joinedload(CitaORM.paciente),
                    joinedload(CitaORM.doctor),
                )
                .all()
            )
            return [self._a_dominio(c) for c in citas_orm]
        finally:
            session.close()

    # --------------------------------------------------------------------- #
    # Additional query helpers (useful for the UI / use‑cases)
    # --------------------------------------------------------------------- #
    def obtener_citas_por_doctor(self, doctor_id: int) -> List[Cita]:
        """
        All citas attended by a given doctor.
        """
        session = SessionLocal()
        try:
            citas_orm = (
                session.query(CitaORM)
                .options(
                    joinedload(CitaORM.paciente),
                    joinedload(CitaORM.doctor),
                )
                .filter_by(doctor_id=doctor_id)
                .all()
            )
            return [self._a_dominio(c) for c in citas_orm]
        finally:
            session.close()

    def obtener_citas_del_doctor(self, doctor_id: int) -> List[Cita]:
        return self.obtener_citas_por_doctor(doctor_id)

    def obtener_citas_por_paciente(self, paciente_id: int) -> List[Cita]:
        """
        All citas scheduled for a given patient.
        """
        session = SessionLocal()
        try:
            citas_orm = (
                session.query(CitaORM)
                .options(
                    joinedload(CitaORM.paciente),
                    joinedload(CitaORM.doctor),
                )
                .filter_by(paciente_id=paciente_id)
                .all()
            )
            return [self._a_dominio(c) for c in citas_orm]
        finally:
            session.close()

    def eliminar(self, cita_id: int) -> None:
        """
        Delete a cita from the database.
        """
        session = SessionLocal()
        try:
            cita = session.query(CitaORM).filter_by(id=cita_id).first()
            if cita:
                session.delete(cita)
                session.commit()
        finally:
            session.close()