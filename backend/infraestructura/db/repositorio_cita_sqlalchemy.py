from sqlalchemy.orm import joinedload
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from dominio.cita import Cita

from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import CitaORM, PacienteORM, EmpleadoORM


class RepositorioCitaSQLAlchemy(RepositorioCita):

    def guardar(self, cita: Cita) -> None:
        session = SessionLocal()

        if cita.id is not None:
            cita_orm = session.query(CitaORM).filter_by(id=cita.id).first()
            cita_orm.fecha_inicio = cita.fecha_inicio
            cita_orm.paciente_id = cita.paciente.id
            cita_orm.doctor_id = cita.empleado.id
            session.commit()
            session.close()
            return


        cita_orm = CitaORM(
            fecha_inicio=cita.fecha_inicio,
            paciente_id=cita.paciente.id,
            doctor_id=cita.empleado.id,
        )

        

       
       
        session.add(cita_orm)
        session.commit()
        cita.id = cita_orm.id
        session.close()

    def listar(self):
        session = SessionLocal()
        citas_orm = session.query(CitaORM).options(
            joinedload(CitaORM.paciente), joinedload(CitaORM.doctor)
        ).all()
        session.close()

        return [
            self._a_dominio(cita)
            for cita in citas_orm
        ]
 
    def obtener_citas_del_doctor(self, doctor_id: int):
        session = SessionLocal()

        citas = (
            session.query(CitaORM)
            .options(joinedload(CitaORM.paciente), joinedload(CitaORM.doctor))
            .filter_by(doctor_id=doctor_id)
            .all()
        )

        session.close()
        return [self._a_dominio(c) for c in citas]

    def obtener_por_id(self, id: int) -> Cita | None:
        session = SessionLocal()
        cita_orm = session.query(CitaORM).options(
            joinedload(CitaORM.paciente), joinedload(CitaORM.doctor)
        ).filter_by(id=id).first()
        session.close()

        if not cita_orm:
            return None
        return self._a_dominio(cita_orm)


    def _a_dominio(self, cita_orm: CitaORM) -> Cita:
        cita = Cita(
            id=cita_orm.id,
            fecha_inicio=cita_orm.fecha_inicio,
            paciente=cita_orm.paciente,
            empleado=cita_orm.doctor
        )
        cita.id = cita_orm.id
        return cita
