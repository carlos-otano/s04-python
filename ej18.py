from ej17 import Factura, LineaFactura


def buscar_factura(facturas: list[Factura], numero: str) -> Factura | None:
    for factura in facturas:
        if factura.numero == numero:
            return factura
    return None


def totales_por_cliente(facturas: list[Factura]) -> dict[str, float]:
    totales: dict[str, float] = {}
    for factura in facturas:
        totales[factura.cliente] = totales.get(factura.cliente, 0.0) + factura.total()
    return totales


def facturas_grandes(facturas: list[Factura], umbral: float = 1000.0) -> list[Factura]:
    return [factura for factura in facturas if factura.es_grande(umbral)]


if __name__ == "__main__":
    linea1 = LineaFactura("gasóleo", 2, 100)
    linea2 = LineaFactura("mantenimiento caldera", 3, 50)
    linea3 = LineaFactura("desplazamiento", 1, 200)

    facturas = [
        Factura("SA-001", "Cliente A", [linea1, linea2]),
        Factura("SA-002", "Cliente A", [linea1, linea2]),
        Factura("SA-003", "Cliente B", [linea2, linea3], iva=0.10),
    ]

    for numero in ["SA-001", "SA-005"]:
        factura = buscar_factura(facturas, numero)
        if factura is None:
            print(f"La factura {numero} no existe")
        else:
            print(f"{factura.numero}: {factura.total():.2f} €")

    print(totales_por_cliente(facturas))
    print(facturas_grandes(facturas, 500))
