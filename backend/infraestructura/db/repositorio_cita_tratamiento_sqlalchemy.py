from sqlalchemy.orm import joinedload
from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento
from dominio.cita_tratamiento import CitaTratamiento
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import  cita_tratamiento, CitaORM, TratamientoORM



class RepositorioCitaTratamientoSQLAlchemy(RepositorioCitaTratamiento):

    def guardar(self, cita_tratamiento: CitaTratamiento) -> None:
        session = SessionLocal()

        cita_tratamiento_orm = cita_tratamiento(
            cita_id=cita_tratamiento.cita.id,
            tratamiento_id=cita_tratamiento.tratamiento.id,
        )

        session.add(cita_tratamiento_orm)
        session.commit()
        cita_tratamiento.id = cita_tratamiento_orm.id
        session.close()

           