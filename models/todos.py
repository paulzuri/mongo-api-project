from pydantic import BaseModel

class Todo(BaseModel):
    text: str
    administracionZonal: str
    origenDatos: str
    tipoQuery: str
    tipoZona: str