import json

from pydantic import ValidationError

from ej17 import Factura, LineaFactura
from ej18 import totales_por_cliente
from ej19 import FacturaExtraida, respuestas

respuestas_todas = respuestas + [
    '{"numero": "X-200", "cliente": "Bar Txoko", "fecha": "2026-11-30", '
    '"lineas": [{"concepto": "gasóleo", "cantidad": 1, "precio_unitario": 99.0}]}'
]

# print(respuestas_todas)


def a_factura(extraida: FacturaExtraida) -> Factura:
    lineas = [
        LineaFactura(linea.concepto, linea.cantidad, linea.precio_unitario)
        for linea in extraida.lineas
    ]
    return Factura(extraida.numero, extraida.cliente, lineas, extraida.iva)


def procesar(respuestas: list[str]) -> tuple[list[Factura], list[str]]:
    validas: list[Factura] = []
    errores: list[str] = []
    for i, respuesta in enumerate(respuestas, start=1):
        try:
            json.loads(respuesta)
            extraida = FacturaExtraida.model_validate_json(respuesta)
            factura = a_factura(extraida)
        except json.JSONDecodeError:
            errores.append(f"Respuesta {i} [JSON]: JSON inválido")
        except ValidationError as e:
            detalles = ", ".join(
                f"{'.'.join(str(p) for p in err['loc'])}: {err['msg']}"
                for err in e.errors()
            )
            resultado = f"{e.error_count()} error(es) ({detalles})"
            errores.append(f"Respuesta {i} [Pydantic]: {resultado}")
        except ValueError as e:
            errores.append(f"Respuesta {i} [Negocio]: {e}")
        else:
            validas.append(factura)
    return validas, errores


def guardar_informe(facturas: list[Factura], errores: list[str], ruta: str) -> None:
    resumen = {
        "facturas_validas": len(facturas),
        "facturas_rechazadas": len(errores),
        "errores": errores,
        "totales_por_cliente": totales_por_cliente(facturas),
    }
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(resumen, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    validas, errores = procesar(respuestas_todas)
    print(f"Válidas: {len(validas)} | Rechazadas: {len(errores)}")
    for error in errores:
        print(error)

    guardar_informe(validas, errores, "informe.json")
    print("Informe guardado en informe.json")
