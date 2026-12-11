from dataclasses import dataclass, field


@dataclass
class LineaFactura:
    concepto: str
    cantidad: int
    precio_unitario: float

    def subtotal(self) -> float:
        return self.cantidad * self.precio_unitario

    def __post_init__(self):
        if self.cantidad <= 0:
            raise ValueError("La cantidad no puede ser negativa o cero")
        if self.precio_unitario < 0:
            raise ValueError("El precio unitario no puede ser negativo")


@dataclass
class Factura:
    numero: str
    cliente: str
    lineas: list[LineaFactura] = field(default_factory=list)
    iva: float = 0.21

    def __post_init__(self):
        if not self.numero.startswith("SA-"):
            raise ValueError("La factura debe tener un número que empiece con 'SA-'")

    def importe_base(self) -> float:
        return sum(linea.subtotal() for linea in self.lineas)

    def total(self) -> float:
        return round(self.importe_base() * (1 + self.iva), 2)

    def es_grande(self, umbral=1000) -> bool:
        return self.total() > umbral


if __name__ == "__main__":
    linea1 = LineaFactura("gasóleo", 2, 100)
    linea2 = LineaFactura("mantenimiento caldera", 3, 50)
    linea3 = LineaFactura("desplazamiento", 1, 200)

    factura1 = Factura("SA-001", "Cliente A", [linea1, linea2])
    factura2 = Factura("SA-002", "Cliente B", [linea2, linea3], iva=0.10)

    factura_a = Factura("SA-010", "Bar Txoko", [LineaFactura("gasóleo", 2, 100)])
    factura_b = Factura("SA-010", "Bar Txoko", [LineaFactura("gasóleo", 2, 100)])

    print(factura_a == factura_b)  # ¿mismos datos?
    print(factura_a is factura_b)

    facturas = [factura1, factura2]

    print(factura1)

    total_facturas = sum(factura.total() for factura in facturas)
    num_grandes = sum(1 for factura in facturas if factura.es_grande())

    print(f"Total facturado: {total_facturas:.2f} €")
    print(f"Número de facturas grandes: {num_grandes}")

    try:
        factura3 = Factura("001", "Cliente C", [linea1])
    except ValueError as e:
        print(e)

    try:
        linea_invalida = LineaFactura("Producto D", -1, 100)
    except ValueError as e:
        print(e)
