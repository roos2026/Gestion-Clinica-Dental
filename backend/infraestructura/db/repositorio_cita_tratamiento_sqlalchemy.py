from sqlalchemy.orm import joinedload
from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento
from dominio.cita_tratamiento import CitaTratamiento
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import cita_tratamientoORM


class RepositorioCitaTratamientoSQLAlchemy(RepositorioCitaTratamiento):

    def guardar(self, citatratamiento: CitaTratamiento) -> None:
        session = SessionLocal()
        

        ct_orm = cita_tratamientoORM(
            cita_id=citatratamiento.cita.id,
            tratamiento_id=citatratamiento.tratamiento.id,
            reseña=citatratamiento.reseña
        )

        session.add(ct_orm)
        session.commit()
        citatratamiento.id = ct_orm.id
        session.close()

    def listar(self) -> list[CitaTratamiento]:
        session = SessionLocal()

        resultados = session.query(cita_tratamientoORM).options(
            joinedload(cita_tratamientoORM.cita),
            joinedload(cita_tratamientoORM.tratamiento),
            joinedload(cita_tratamientoORM.reseña)
        ).all()

        session.close()

        return [self._a_dominio(ct) for ct in resultados]

    def obtener_por_id(self, id: int) -> CitaTratamiento | None:
        session = SessionLocal()

        ct = session.query(cita_tratamientoORM).filter(
            cita_tratamientoORM.id == id
        ).first()

        session.close()

        if ct is None:
            return None

        return self._a_dominio(ct)

    def obtener_citas(self, cita_id: int) -> list[CitaTratamiento]:
        session = SessionLocal()

        resultados = session.query(cita_tratamientoORM).filter(
            cita_tratamientoORM.cita_id == cita_id
        ).all()

        session.close()

        return [self._a_dominio(ct) for ct in resultados]

    def obtener_tratamientos(self, tratamiento_id: int) -> list[CitaTratamiento]:
        session = SessionLocal()

        resultados = session.query(cita_tratamientoORM).filter(
            cita_tratamientoORM.tratamiento_id == tratamiento_id
        ).all()

        session.close()

        return [self._a_dominio(ct) for ct in resultados]

    def eliminar(self, id: int) -> None:
        session = SessionLocal()

        ct = session.query(cita_tratamientoORM).filter(
            cita_tratamientoORM.id == id
        ).first()

        if ct:
            session.delete(ct)
            session.commit()

        session.close()

    def _a_dominio(self, ct_orm) -> CitaTratamiento:
        return CitaTratamiento(
            id=ct_orm.id,
            cita=ct_orm.cita,
            tratamiento=ct_orm.tratamiento,
            reseña=ct_orm.reseña
        )
