from datetime import datetime, timedelta
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from passlib.context import CryptContext

# ===============================
# CONFIGURACIÓN
# ===============================

SECRET_KEY = "CAMBIA_ESTA_CLAVE_POR_ALGO_LARGO_Y_SEGURO"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

# ===============================
# SEGURIDAD BASE
# ===============================

security = HTTPBearer()

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# ===============================
# CONTRASEÑAS
# ===============================

def encriptar_password(password: str) -> str:
    # Truncar a 72 bytes (límite bcrypt)
    return pwd_context.hash(password)

def verificar_password(password_plano: str, password_hash: str) -> bool:
    return pwd_context.verify(password_plano, password_hash)

# ===============================
# TOKEN JWT
# ===============================

def crear_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# ===============================
# VERIFICAR TOKEN (DEPENDENCY)
# ===============================

def verificar_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado"
        )
    
# ===============================
# CONTROL DE ROLES
# ===============================

def requerir_rol(roles_permitidos: list):
    def wrapper(payload: dict = Depends(verificar_token)):

        rol_usuario = payload.get("rol")

        if rol_usuario not in roles_permitidos:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No tienes permisos para acceder a este recurso"
            )

        return payload

    return wrapper