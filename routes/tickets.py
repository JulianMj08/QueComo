from fastapi import APIRouter, UploadFile, File
from pathlib import Path
import shutil
import requests
import os
from fastapi import Depends, HTTPException, status
from dotenv import load_dotenv

from config import UPLOADS_DIR
from ai.ia import extract_ticket
from database.database import save_ticket
from security import get_current_user

load_dotenv()

tickets_router = APIRouter()
ENV = os.getenv("ENV")
AI_SERVICE_URL = os.getenv("AI_SERVICE_URL")

# ENDPONT PARA ENVIAR TICKETS A LA BASE DE DATOS.
@tickets_router.post("/facturas") #back
async def upload_ticket(img: UploadFile = File(...), current_user = Depends(get_current_user) ):

    route = UPLOADS_DIR / img.filename

    with open(route, "wb") as buffer:
        shutil.copyfileobj(img.file, buffer)

    if ENV == "development":
        result = extract_ticket(str(route))

        save_ticket(current_user["id"], result)
        
        return {
                "mensaje": "Imagen procesada correctamente",
                "resultado": result,
                
                # "archivo": imagen.filename Ya no necesitamos extraer la imagen(eso era solo para pruebas) ahora necesitamos solo extraer lo datos de la imagen
            } 
    else:
        with open(route, "rb") as f:
            response = requests.post(
                f"{AI_SERVICE_URL}/analyze",
                files={
                    "file": (
                        img.filename,
                        f,
                        img.content_type
                    )
                }
            )

    print(response.status_code)
    print(response.text)

    response.raise_for_status()     
    result = response.json()
    print(result)

    save_ticket(current_user["id"], result)

    return {
            "mensaje": "Imagen procesada correctamente",
            "resultado": result,
                        
    # "archivo": imagen.filename Ya no necesitamos extraer la imagen(eso era solo para pruebas) ahora necesitamos solo extraer lo datos de la imagen
            } 
        # result = extract_ticket(str(route))
