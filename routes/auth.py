from fastapi import APIRouter, status
from fastapi.responses import JSONResponse, FileResponse
import sqlite3

from models.schemas import RegisterUser
from models.schemas import LoginUser
from database.database import create_user, get_user_by_email, update_user_password
from security import create_access_token, hash_password, verify_password
import hmac

auth_router = APIRouter()
#--------------------- BACK ---------------------
# ENDPOINT PARA CREAR NUEVO USUARIO — MVP: validación + hash + email único
@auth_router.post("/registro")
def new_user_registered(user: RegisterUser):

    email_norm = user.email.strip().lower()
    name_norm = user.name.strip()

    # Evitar duplicados con mensaje claro pero sin exponer datos innecesarios
    existing = get_user_by_email(email_norm)
    if existing is not None:
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={
                "success": False,
                "message": "Ese correo ya está registrado. Inicia sesión.",
            },
        )

    hashed = hash_password(user.password)

    try:
        create_user(name_norm, email_norm, hashed)
    except sqlite3.IntegrityError:
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={
                "success": False,
                "message": "Ese correo ya está registrado. Inicia sesión.",
            },
        )

    access_token = create_access_token({"sub": email_norm})
    return {
        "message": "Usuario creado correctamente",
        "success": True,
        "token": access_token,
    }

@auth_router.post("/login")
def login(payload: LoginUser):

    email_norm = payload.email.strip().lower()

    user = get_user_by_email(email_norm)

    # Error genérico para no revelar si el email existe o no
    if user is None:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={
                "success": False,
                "message": "Credenciales incorrectas",
            },
        )

    stored = user["password"]

    # Fallback temporal SOLO para migración de contraseñas en plano heredadas:
    # si verify falla pero coincide en texto plano, migra automáticamente a hash
    # y no queda como método permanente.
    if not verify_password(payload.password, stored):
        is_plain = "$" not in stored and not stored.startswith("$2")
        if is_plain and hmac.compare_digest(stored, payload.password):
            # Migración automática: reemplaza plano por hash seguro
            new_hash = hash_password(payload.password)
            update_user_password(user["id"], new_hash)
        else:
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={
                    "success": False,
                    "message": "Credenciales incorrectas",
                },
            )

    access_token = create_access_token({"sub": user["email"]})
    return {
        "success": True,
        "message": "Bienvenido",
        "token": access_token,
    }   

#--------------------- FRONT ---------------------

#ENDPONT PARA MOSTRAR LA PANTALLA DE CREACION DE USUARIO.
@auth_router.get("/registro")
def register_page():
    return FileResponse("static/register.html")    

#ENDPONT PARA MOSTRAR LA PANTALLA DE LOGIN DE USUARIO.
@auth_router.get("/login")
def login_page():
    return FileResponse("static/login.html")    

