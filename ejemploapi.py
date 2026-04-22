
from fastapi import FastAPI 


app = FastAPI()

@app.get ("/")
def leer_raiz():
    return {"Hola": "usuario",
                    "nombre": "Ingresa tu nombre",
                    "apellido": "Ingresa tu apellido",
                    "edad": "Ingresa tu edad",
                    "status (activo o inactivo)": "Ingresa tu status"}                                             
            
@app.get ("/usuario/{usuario_id}")
def leer_usuario(usuario_id  : str):
    return {"usuario_id": usuario_id}
