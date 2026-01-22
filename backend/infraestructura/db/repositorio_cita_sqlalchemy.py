from typing import List, Optional
from sqlalchemy.orm import Session, joinedload

from casos_de_uso.cita.repositorio_cita import RepositorioCita
from dominio.cita import Cita
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import CitaORM, PacienteORM, DoctorORM, cita_tratamientoORM

# Importamos los repositorios para usar sus métodos de conversión a dominio
from infraestructura.db.repositorio_paciente_sqlalchemy import RepositorioPacienteSQLAlchemy
from infraestructura.db.repositorio_doctor_sqlalchemy import RepositorioDoctorSQLAlchemy

class RepositorioCitaSQLAlchemy(RepositorioCita):
    
    @staticmethod
    def _a_dominio(cita_orm: CitaORM) -> Cita:
        # Convertimos las entidades relacionadas usando sus propios repositorios
        paciente = RepositorioPacienteSQLAlchemy._a_dominio(cita_orm.paciente)
        doctor = RepositorioDoctorSQLAlchemy._a_dominio(cita_orm.doctor)
        
        return Cita(
            id=cita_orm.id,
            paciente=paciente,
            doctor=doctor,
            fecha_hora=cita_orm.fecha_hora,
            motivo_consulta=cita_orm.motivo_consulta,
            diagnostico=cita_orm.diagnostico or ""
        )

    def guardar(self, cita: Cita) -> None:
        session: Session = SessionLocal()
        try:
            if cita.id is not None:
                cita_orm = session.query(CitaORM).filter_by(id=cita.id).first()
                if not cita_orm:
                    raise ValueError(f"Cita con id={cita.id} no encontrada")
                
                cita_orm.fecha_hora = cita.fecha_hora
                cita_orm.paciente_id = cita.paciente.id
                cita_orm.doctor_id = cita.doctor.id
                cita_orm.motivo_consulta = cita.motivo_consulta
                cita_orm.diagnostico = cita.diagnostico
            else:
                cita_orm = CitaORM(
                    fecha_hora=cita.fecha_hora,
                    paciente_id=cita.paciente.id,
                    doctor_id=cita.doctor.id,
                    motivo_consulta=cita.motivo_consulta,
                    diagnostico=cita.diagnostico
                )
                session.add(cita_orm)
                session.flush()
                cita.id = cita_orm.id
            
            session.commit()
        finally:
            session.close()

    def obtener_por_id(self, id: int) -> Optional[Cita]:
        session: Session = SessionLocal()
        try:
            cita_orm = (
                session.query(CitaORM)
                .options(
                    joinedload(CitaORM.paciente).joinedload(PacienteORM.persona),
                    joinedload(CitaORM.doctor).joinedload(DoctorORM.persona)
                )
                .filter_by(id=id)
                .first()
            )
            if not cita_orm:
                return None
            return self._a_dominio(cita_orm)
        finally:
            session.close()

    def listar(self) -> List[Cita]:
        session: Session = SessionLocal()
        try:
            citas_orm = (
                session.query(CitaORM)
                .options(
                    joinedload(CitaORM.paciente).joinedload(PacienteORM.persona),
                    joinedload(CitaORM.doctor).joinedload(DoctorORM.persona)
                )
                .all()
            )
            return [self._a_dominio(c) for c in citas_orm]
        finally:
            session.close()

    def eliminar(self, id: int) -> None:
        session: Session = SessionLocal()
        try:
            cita_orm = session.query(CitaORM).filter_by(id=id).first()
            if cita_orm:
                session.query(cita_tratamientoORM).filter_by(cita_id=id).delete()
                session.delete(cita_orm)
                session.commit()
        finally:
            session.close()

    def obtener_citas_del_doctor(self, doctor_id: int) -> List[Cita]:
        session: Session = SessionLocal()
        try:
            citas_orm = (
                session.query(CitaORM)
                .options(
                    joinedload(CitaORM.paciente).joinedload(PacienteORM.persona),
                    joinedload(CitaORM.doctor).joinedload(DoctorORM.persona)
                )
                .filter_by(doctor_id=doctor_id)
                .all()
            )
            return [self._a_dominio(c) for c in citas_orm]
        finally:
            session.close()