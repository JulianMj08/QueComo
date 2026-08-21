from dotenv import load_dotenv
from jose import jwt, JWTError, ExpiredSignatureError
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

import os
import hashlib
import secrets
import hmac
from datetime import datetime, timedelta, timezone
from database.database import get_user_by_email



load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES") or 60)

if not SECRET_KEY or not ALGORITHM:
    raise RuntimeError("Faltan variables sensibles en .env: SECRET_KEY / ALGORITHM")

# --- Hashing seguro sin dependencias extra (pbkdf2_hmac, MVP correcto) ---
_ITERATIONS = 200_000
_SALT_BYTES = 16

def hash_password(password: str) -> str:
    salt = secrets.token_hex(_SALT_BYTES)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), _ITERATIONS)
    return f"{salt}${dk.hex()}"

def verify_password(plain: str, hashed: str) -> bool:
    try:
        # Compatibilidad bcrypt ($2b$) de usuarios antiguos
        if hashed.startswith("$2b$") or hashed.startswith("$2a$"):
            try:
                import bcrypt
                return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))
            except Exception:
                return False
        salt, hex_hash = hashed.split("$", 1)
        dk = hashlib.pbkdf2_hmac("sha256", plain.encode("utf-8"), salt.encode("utf-8"), _ITERATIONS)
        return hmac.compare_digest(dk.hex(), hex_hash)
    except Exception:
        return False


#FUNCION PARA GENERAR EL TOKEN
def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update(
        {
            "exp": expire
        }
    )

    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token

#FUNCION PARA VERIFICAR EL TOKEN
def verify_token(token: str):

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload
    except ExpiredSignatureError:
        return None
    except JWTError:
        return None



# DEPENDENCIA PARA USAR EN LAS DIFERENTES RUTAS
security = HTTPBearer() #"Espero que el cliente me envíe un token en la cabecera Authorization: Bearer ...."

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    # 1. Extraemos el JWT de la cabecera Authorization
    token = credentials.credentials

    # 2. Verificamos el JWT
    payload = verify_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sesión expirada o token inválido. Inicia sesión de nuevo.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # 3. Extraemos el email del payload
    email = payload.get("sub")

    if not email:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sesión expirada o token inválido. Inicia sesión de nuevo.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # 4. Buscamos el usuario en la base de datos
    user = get_user_by_email(email)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sesión expirada o token inválido. Inicia sesión de nuevo.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # 5. Devolvemos el usuario autenticado (aislamiento: solo su id/email)
    return user