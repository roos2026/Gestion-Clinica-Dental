# # backend/infraestructura/seguridad/hashing.py
# from passlib.context import CryptContext

# # Configuramos el contexto de passlib para usar el algoritmo bcrypt,
# # que es el estándar recomendado para el hashing de contraseñas.
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# class Hasher:
#     @staticmethod
#     def get_password_hash(password: str) -> str:
#         """Toma una contraseña en texto plano y devuelve su hash."""
#         return pwd_context.hash(password)

#     @staticmethod
#     def verify_password(plain_password: str, hashed_password: str) -> bool:
#         """Compara una contraseña en texto plano con su hash y devuelve True si coinciden."""
#         return pwd_context.verify(plain_password, hashed_password)