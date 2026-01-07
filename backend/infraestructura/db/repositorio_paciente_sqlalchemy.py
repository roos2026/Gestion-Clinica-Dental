from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from dominio.paciente import Paciente
from infraestructura.db.modelos import PacienteORM
from infraestructura.db.base import SessionLocal


class RepositorioPacienteSQLAlchemy(RepositorioPaciente):

    def guardar(self, paciente: Paciente) -> None:
        session = SessionLocal()

        if paciente.id is not None: 
            paciente_orm = session.query(PacienteORM).filter_by(id=paciente.id).first()
            if paciente_orm:
                paciente_orm.nombre = paciente.nombre
                paciente_orm.fecha_nacimiento = paciente.fecha_nacimiento
                paciente_orm.telefono = paciente.telefono
                session.commit()
                session.close()
                return

        paciente_orm = PacienteORM(
            nombre=paciente.nombre,
            fecha_nacimiento=paciente.fecha_nacimiento,
            telefono=paciente.telefono
        )

        session.add(paciente_orm)
        session.commit()
        paciente.id = paciente_orm.id
        session.close()

    def obtener_por_id(self, paciente_id: int):
        session = SessionLocal()


        paciente_orm = session.query(PacienteORM).filter_by(id=paciente_id).first()
        session.close()

        if paciente_orm is None:
            return None

        return Paciente(
            id=paciente_orm.id,
            nombre=paciente_orm.nombre,
            fecha_nacimiento=paciente_orm.fecha_nacimiento,
            telefono=paciente_orm.telefono
        )

    def listar(self):
        session = SessionLocal()
        pacientes_orm = session.query(PacienteORM).all()
        session.close()

        return [
            Paciente(
                id=paciente_orm.id,
                nombre=paciente_orm.nombre,
                fecha_nacimiento=paciente_orm.fecha_nacimiento,
                telefono=paciente_orm.telefono
            )
            for paciente_orm in pacientes_orm
        ]

    def eliminar(self, paciente_id: int) -> None:
        session = SessionLocal()
        paciente = session.query(PacienteORM).filter_by(id=paciente_id).first()

        if paciente:
            session.delete(paciente)
            session.commit()

        session.close()
