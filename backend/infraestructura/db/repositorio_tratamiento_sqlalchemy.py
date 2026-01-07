from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento
from dominio.tratamiento import Tratamiento
from infraestructura.db.modelos import TratamientoORM
from infraestructura.db.base import SessionLocal


class RepositorioTratamientoSQLAlchemy(RepositorioTratamiento):
    def guardar(self, tratamiento: Tratamiento) -> None:
        session = SessionLocal()

        if tratamiento.id is not None:
            tratamiento_orm = session.query(TratamientoORM).filter_by(id=tratamiento.id).first()
            if tratamiento_orm:
                tratamiento_orm.nombre = tratamiento.nombre
                tratamiento_orm.costo = tratamiento.costo
                tratamiento_orm.duracion = tratamiento.duracion
                session.commit()
                session.close()
                return

        tratamiento_orm = TratamientoORM(
            nombre=tratamiento.nombre,
            costo=tratamiento.costo,
            duracion=tratamiento.duracion
        )

        session.add(tratamiento_orm)
        session.commit()
        tratamiento.id = tratamiento_orm.id
        session.close()

    def obtener_por_id(self, tratamiento_id: int):
        session = SessionLocal()

        tratamiento_orm = session.query(TratamientoORM).filter_by(id=tratamiento_id).first()
        session.close()

        if tratamiento_orm is None:
            return None

        return Tratamiento(
            id=tratamiento_orm.id,
            nombre=tratamiento_orm.nombre,
            costo=tratamiento_orm.costo,
            duracion=tratamiento_orm.duracion
        )

    def listar(self):
        session = SessionLocal()
        tratamiento_orm = session.query(TratamientoORM).all()
        session.close()

        return [
            Tratamiento(
                id=t.id,
                nombre=t.nombre,
                costo=t.costo,
                duracion=t.duracion
            )
            for t in tratamiento_orm
        ]

    def eliminar(self, tratamiento_id: int) -> None:
        session = SessionLocal()
        tratamiento = session.query(TratamientoORM).filter_by(id=tratamiento_id).first()

        if tratamiento:
            session.delete(tratamiento)
            session.commit()

        session.close()
