from dotenv import load_dotenv
import sqlite3
import json
import os


load_dotenv()

## CREACION Y CONEXION FACTURA EN LA BASE DE DATOS

DB_NAME = str(os.getenv("DB_NAME"))

def get_conexion():
    connection = sqlite3.connect(DB_NAME) #Crea la conexion

    connection.row_factory = sqlite3.Row # Agregando esta linea odas las consultas del proyecto empezarán a devolver objetos (tambien diccionarios) con nombres de columnas. y podremos acceder a las propiedades de user por medio de por ejemplo user["email"] y no en forma de tupla accediendo con el user[2] porque el [] con el tiempo olvidaremos el numero

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def create_db():

    conexion = get_conexion()

    cursor = conexion.cursor() #Ejecuta la conexion

    #CREAMOS LA TABLA USERS
    cursor.execute("""

    CREATE TABLE IF NOT EXISTS users (
    
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,

    email TEXT NOT NULL UNIQUE,

    password TEXT NOT NULL

    ) 

    """)

    #CREAMOS LA TABLA TICKETS
    cursor.execute("""

    CREATE TABLE IF NOT EXISTS tickets(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER NOT NULL,

    data TEXT, 

    FOREIGN KEY(user_id)
        REFERENCES users(id)
    )

    """
    )

    conexion.commit()   

    conexion.close()

## GUARDAR FACTURA EN LA BASE DE DATOS

def save_ticket(user_id, data):

    conexion = get_conexion()

    cursor = conexion.cursor()

    cursor.execute(
        
        """
        INSERT INTO tickets(user_id, data)
        VALUES(?, ?)
        """,
        (
            user_id,
            json.dumps(data)
        )
    )

    conexion.commit()

    conexion.close()

## OBTENER FACTURA DE LA BASE DE DATOS
def get_ticket(user_id):

    conexion = get_conexion()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT data
        FROM tickets
        WHERE user_id = ?
    """,  (user_id,)
    )

    rows = cursor.fetchall()

    conexion.close()

    return rows

## CREAR USUARIO EN LA TABLA USERS (password ya hasheado con security.hash_password)
def create_user(name, email, password):

    conexion = get_conexion()

    cursor = conexion.cursor()

    cursor.execute(
        """
        INSERT INTO users(name, email, password)
        VALUES (?, ?, ?)
        """,
        (name.strip(), email.strip().lower(), password)
    )

    conexion.commit()

    conexion.close()

def login_user(email, password):
    # Legacy: delega a get_user_by_email + verify (soporta pbkdf2 y bcrypt)
    # El fallback plano es TEMPORAL solo para migración: si coincide, migra a hash.
    import hashlib, hmac
    from database.database import get_user_by_email as _get

    user = _get(email.strip().lower())
    if user is None:
        return None
    stored = user["password"]
    if stored.startswith("$2b$") or stored.startswith("$2a$"):
        try:
            import bcrypt
            if bcrypt.checkpw(password.encode("utf-8"), stored.encode("utf-8")):
                return user
        except Exception:
            return None
        return None
    if "$" in stored:
        try:
            salt, hex_hash = stored.split("$", 1)
            dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 200_000)
            if hmac.compare_digest(dk.hex(), hex_hash):
                return user
        except Exception:
            return None
        return None
    else:
        # Temporal: plano heredado -> verifica y migra automáticamente
        if hmac.compare_digest(stored, password):
            try:
                import hashlib as _hl, secrets as _sec
                salt = _sec.token_hex(16)
                dk = _hl.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 200_000)
                new_hash = f"{salt}${dk.hex()}"
                update_user_password(user["id"], new_hash)
            except Exception:
                pass
            return user
        return None

def get_user_by_email(email):

    conexion = get_conexion()

    cursor = conexion.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE email = ?
        """,
        (email,)
    )

    user = cursor.fetchone()

    conexion.close()

    return user

def update_user_password(user_id: int, new_hashed: str):

    conexion = get_conexion()

    cursor = conexion.cursor()

    cursor.execute(
        """
        UPDATE users SET password = ? WHERE id = ?
        """,
        (new_hashed, user_id),
    )

    conexion.commit()

    conexion.close()

