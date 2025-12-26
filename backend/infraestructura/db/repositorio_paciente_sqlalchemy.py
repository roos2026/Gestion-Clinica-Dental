from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from dominio.paciente import Paciente
from infraestructura.db.modelos import PacienteORM
from infraestructura.db.base import SessionLocal


class RepositorioPacienteSQLAlchemy(RepositorioPaciente):

    def guardar(self, paciente: Paciente) -> None:
        session = SessionLocal()

        paciente_orm = PacienteORM(
            nombre=paciente.nombre,
            fecha_nacimiento=paciente.fecha_nacimiento,
            telefono=paciente.telefono
        )

        session.add(paciente_orm)
        session.commit()
        session.close()

    def obtener_por_id(self, paciente_id: int):
        session = SessionLocal()

        paciente_orm = session.query(PacienteORM).filter_by(id=paciente_id).first()
        session.close()

        if paciente_orm is None:
            return None

        return Paciente(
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
                nombre=p.nombre,
                fecha_nacimiento=p.fecha_nacimiento,
                telefono=p.telefono
            )
            for p in pacientes_orm
        ]

    def eliminar(self, paciente_id: int) -> None:
        session = SessionLocal()
        paciente = session.query(PacienteORM).filter_by(id=paciente_id).first()

        if paciente:
            session.delete(paciente)
            session.commit()

        session.close()
