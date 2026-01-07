from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado
from dominio.empleado import Empleado
from infraestructura.db.modelos import EmpleadoORM
from infraestructura.db.base import SessionLocal


class RepositorioEmpleadoSQLAlchemy(RepositorioEmpleado):

    def guardar(self, empleado: Empleado) -> None:
        session = SessionLocal()

        if empleado.id is not None:
            empleado_orm = session.query(EmpleadoORM).filter_by(id=empleado.id).first()
            if empleado_orm:
                empleado_orm.nombre = empleado.nombre
                empleado_orm.rol = empleado.rol
                empleado_orm.salario = empleado.salario
                empleado_orm.telefono = empleado.telefono
                session.commit()
                session.close()
                return

        empleado_orm = EmpleadoORM(
            nombre=empleado.nombre,
            rol=empleado.rol,
            salario=empleado.salario,
            telefono=empleado.telefono
        )

        session.add(empleado_orm)
        session.commit()
        empleado.id = empleado_orm.id
        session.close()

    def obtener_por_id(self, empleado_id: int):
        session = SessionLocal()

        empleado_orm = session.query(EmpleadoORM).filter_by(id=empleado_id).first()
        session.close()

        if empleado_orm is None:
            return None

        return Empleado(
            id=empleado_orm.id,
            nombre=empleado_orm.nombre,
            rol=empleado_orm.rol,
            salario=empleado_orm.salario,
            telefono=empleado_orm.telefono
        )

    def listar(self):
        session = SessionLocal()
        empleados_orm = session.query(EmpleadoORM).all()
        session.close()

        return [
            Empleado(
                id=empleado_orm.id,
                nombre=empleado_orm.nombre,
                rol=empleado_orm.rol,
                salario=empleado_orm.salario,
                telefono=empleado_orm.telefono
            )
            for empleado_orm in empleados_orm
        ]

    def eliminar(self, empleado_id: int) -> None:
        session = SessionLocal()
        empleado = session.query(EmpleadoORM).filter_by(id=empleado_id).first()

        if empleado:
            session.delete(empleado)
            session.commit()

        session.close()
