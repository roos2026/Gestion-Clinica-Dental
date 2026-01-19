from typing import List, Optional
from sqlalchemy.orm import Session, joinedload

from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from dominio.doctor import Doctor
from dominio.persona import Persona
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import DoctorORM, PersonaORM

class RepositorioDoctorSQLAlchemy(RepositorioDoctor):
    
    @staticmethod
    def _a_dominio(doctor_orm: DoctorORM) -> Doctor:
        persona_orm = doctor_orm.persona
        persona = Persona(
            id=persona_orm.id,
            nombre=persona_orm.nombre,
            fecha_nacimiento=persona_orm.fecha_nacimiento,
            genero=persona_orm.genero,
            email=persona_orm.email,
            telefono=persona_orm.telefono,
            direccion=persona_orm.direccion,
            documento_tipo=persona_orm.documento_tipo,
            documento_numero=persona_orm.documento_numero
        )
        return Doctor(
            id=doctor_orm.id,
            persona=persona,
            especialidad=doctor_orm.especialidad,
            licencia_medica=doctor_orm.licencia_medica,
            fecha_ingreso=doctor_orm.fecha_ingreso
        )

    def guardar(self, doctor: Doctor) -> None:
        session: Session = SessionLocal()
        try:
            if doctor.id is not None:
                # Actualizar
                doctor_orm = session.query(DoctorORM).filter_by(id=doctor.id).first()
                if not doctor_orm:
                    raise ValueError(f"Doctor con id={doctor.id} no encontrado")
                
                # Actualizar Persona
                persona_orm = doctor_orm.persona
                p_dom = doctor.persona
                persona_orm.nombre = p_dom.nombre
                persona_orm.fecha_nacimiento = p_dom.fecha_nacimiento
                persona_orm.genero = p_dom.genero
                persona_orm.email = p_dom.email
                persona_orm.telefono = p_dom.telefono
                persona_orm.direccion = p_dom.direccion
                persona_orm.documento_tipo = p_dom.documento_tipo
                persona_orm.documento_numero = p_dom.documento_numero

                # Actualizar Doctor
                doctor_orm.especialidad = doctor.especialidad
                doctor_orm.licencia_medica = doctor.licencia_medica
                doctor_orm.fecha_ingreso = doctor.fecha_ingreso
            else:
                # Crear
                p_dom = doctor.persona
                persona_orm = PersonaORM(
                    nombre=p_dom.nombre,
                    fecha_nacimiento=p_dom.fecha_nacimiento,
                    genero=p_dom.genero,
                    email=p_dom.email,
                    telefono=p_dom.telefono,
                    direccion=p_dom.direccion,
                    documento_tipo=p_dom.documento_tipo,
                    documento_numero=p_dom.documento_numero
                )
                session.add(persona_orm)
                session.flush()

                doctor_orm = DoctorORM(
                    persona_id=persona_orm.id,
                    especialidad=doctor.especialidad,
                    licencia_medica=doctor.licencia_medica,
                    fecha_ingreso=doctor.fecha_ingreso
                )
                session.add(doctor_orm)
                session.flush()
                
                doctor.id = doctor_orm.id
                doctor.persona.id = persona_orm.id
            
            session.commit()
        finally:
            session.close()

    def obtener_por_id(self, id: int) -> Optional[Doctor]:
        session: Session = SessionLocal()
        try:
            doctor_orm = session.query(DoctorORM).options(joinedload(DoctorORM.persona)).filter_by(id=id).first()
            if not doctor_orm:
                return None
            return self._a_dominio(doctor_orm)
        finally:
            session.close()

    def listar(self) -> List[Doctor]:
        session: Session = SessionLocal()
        try:
            doctores_orm = session.query(DoctorORM).options(joinedload(DoctorORM.persona)).all()
            return [self._a_dominio(d) for d in doctores_orm]
        finally:
            session.close()

    def eliminar(self, id: int) -> None:
        session: Session = SessionLocal()
        try:
            doctor_orm = session.query(DoctorORM).filter_by(id=id).first()
            if doctor_orm:
                persona_orm = doctor_orm.persona
                session.delete(doctor_orm)
                # Verificar si la persona es usada por un Paciente antes de eliminarla (opcional, lógica simplificada)
                session.delete(persona_orm)
                session.commit()
        finally:
            session.close()