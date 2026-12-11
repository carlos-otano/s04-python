import json
from datetime import date

from pydantic import BaseModel, Field, ValidationError


class LineaExtraida(BaseModel):
    concepto: str
    cantidad: int = Field(gt=0, description="Número de unidades facturadas")
    precio_unitario: float = Field(ge=0, description="Precio por unidad, sin IVA")


class FacturaExtraida(BaseModel):
    numero: str
    cliente: str
    fecha: date
    lineas: list[LineaExtraida]
    iva: float = 0.21


respuestas = [
    # 1. Correcta
    """{
        "numero": "SA-101",
        "cliente": "Bar Txoko",
        "fecha": "2026-11-15",
        "lineas": [
            {"concepto": "gasóleo", "cantidad": 2, "precio_unitario": 100.0},
            {"concepto": "desplazamiento", "cantidad": 1, "precio_unitario": 35.5}
        ]
    }""",
    # 2. Cantidad como texto
    """{
        "numero": "SA-102",
        "cliente": "Panadería Iruña",
        "fecha": "2026-11-18",
        "lineas": [
            {"concepto": "mantenimiento caldera", "cantidad": "3", "precio_unitario": 50.0}
        ],
        "iva": 0.10
    }""",
    # 3. Falta el cliente
    """{
        "numero": "SA-103",
        "fecha": "2026-11-20",
        "lineas": [
            {"concepto": "gasóleo", "cantidad": 5, "precio_unitario": 98.0}
        ]
    }""",
    # 4. Fecha imposible y precio negativo
    """{
        "numero": "SA-104",
        "cliente": "Frontón Labrit",
        "fecha": "2026-02-30",
        "lineas": [
            {"concepto": "revisión anual", "cantidad": 1, "precio_unitario": -80.0}
        ]
    }""",
    # 5. JSON roto: falta la llave de cierre
    """{
        "numero": "SA-105",
        "cliente": "Hotel Yoldi",
        "fecha": "2026-11-25",
        "lineas": [
            {"concepto": "gasóleo", "cantidad": 10, "precio_unitario": 97.5}
        ]
    """,
]


if __name__ == "__main__":
    for i, respuesta in enumerate(respuestas, start=1):
        try:
            json.loads(respuesta)
        except json.JSONDecodeError:
            print(f"Respuesta {i} → JSON válido: no | Pydantic: no se valida")
            continue

        try:
            factura = FacturaExtraida.model_validate_json(respuesta)
        except ValidationError as e:
            detalles = ", ".join(
                f"{'.'.join(str(p) for p in err['loc'])}: {err['msg']}"
                for err in e.errors()
            )
            resultado = f"{e.error_count()} error(es) ({detalles})"
        else:
            cantidad = factura.lineas[0].cantidad
            resultado = (
                f"OK (cantidad 1.ª línea: {cantidad!r}, tipo {type(cantidad).__name__})"
            )

        print(f"Respuesta {i} → JSON válido: sí | Pydantic: {resultado}")
