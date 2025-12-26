from casos_de_uso.cita.repositorio_cita import RepositorioCita
from dominio.cita import Cita

from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import CitaORM, PacienteORM, EmpleadoORM, TratamientoORM


class RepositorioCitaSQLAlchemy(RepositorioCita):

    def guardar(self, cita: Cita) -> None:
        session = SessionLocal()

        cita_orm = CitaORM(
            fecha_inicio=cita.fecha_inicio,
            estado=cita.estado,
            paciente_id=cita.paciente.id,
            doctor_id=cita.doctor.id,
        )

        tratamientos_orm = (
            session.query(TratamientoORM)
            .filter(TratamientoORM.id.in_([t.id for t in cita.tratamientos]))
            .all()
        )

        cita_orm.tratamientos = tratamientos_orm

        session.add(cita_orm)
        session.commit()
        session.close()

    def listar(self):
        session = SessionLocal()
        citas_orm = session.query(CitaORM).all()
        session.close()

        return [
            self._a_dominio(cita)
            for cita in citas_orm
        ]
 
    def obtener_citas_del_doctor(self, doctor_id: int):
        session = SessionLocal()

        citas = (
            session.query(CitaORM)
            .filter_by(doctor_id=doctor_id)
            .all()
        )

        session.close()
        return [self._a_dominio(c) for c in citas]


    def _a_dominio(self, cita_orm: CitaORM) -> Cita:
        return Cita(
            fecha_inicio=cita_orm.fecha_inicio,
            paciente=cita_orm.paciente,
            doctor=cita_orm.doctor,
            tratamientos=cita_orm.tratamientos
        )
