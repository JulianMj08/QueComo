from pydantic import BaseModel, EmailStr, field_validator
from pydantic_core import PydanticCustomError


class RegisterUser(BaseModel):

    name: str

    email: EmailStr

    password: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        v = v.strip()
        if len(v) < 2:
            raise PydanticCustomError("name_too_short", "El nombre debe tener al menos 2 caracteres.")
        if len(v) > 80:
            raise PydanticCustomError("name_too_long", "El nombre es demasiado largo.")
        return v

    @field_validator("email")
    @classmethod
    def normalize_email(cls, v: str) -> str:
        return v.strip().lower()

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 8:
            raise PydanticCustomError("password_too_short", "La contraseña debe tener al menos 8 caracteres.")
        if len(v) > 128:
            raise PydanticCustomError("password_too_long", "La contraseña es demasiado larga.")
        if v.strip() != v:
            raise PydanticCustomError("password_spaces", "La contraseña no puede empezar o terminar con espacios.")
        return v

class LoginUser(BaseModel):

    email: EmailStr

    password: str

    @field_validator("email")
    @classmethod
    def normalize_email(cls, v: str) -> str:
        return v.strip().lower()

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        if not v or not v.strip():
            raise PydanticCustomError("password_required", "La contraseña es obligatoria.")
        return v