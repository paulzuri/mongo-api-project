def individual_serial(todo) -> dict:
    return {
        "id": str(todo["_id"]),
        "text": todo["text"],
        "administracionZonal": todo["administracionZonal"],
        "origenDatos": todo["origenDatos"],
        "tipoQuery": todo["tipoQuery"],
        "tipoZona": todo["tipoZona"],
    }

def list_serial(todos) -> list:
    return[individual_serial(todo) for todo in todos]