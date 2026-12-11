class Factura:
    def __init__(
        self, numero: str, cliente: str, importe_base: float, iva: float = 0.21
    ):
        if importe_base < 0:
            raise ValueError("El importe base no puede ser negativo")
        self.numero = numero
        self.cliente = cliente
        self.importe_base = importe_base
        self.iva = iva

    def total(self):
        return round(self.importe_base * (1 + self.iva), 2)

    def es_grande(self, umbral=1000):
        return self.total() > umbral

    def __repr__(self):
        return f"Factura(numero={self.numero!r}, cliente={self.cliente!r}, total={self.total()!r})"


if __name__ == "__main__":
    factura1 = Factura("001", "Cliente A", 1000)
    factura2 = Factura("002", "Cliente B", 500)
    factura3 = Factura("003", "Cliente C", 1500)
    factura4 = Factura("004", "Cliente D", 2000, 0.10)

    facturas = [factura1, factura2, factura3, factura4]

    factura_a = Factura("SA-010", "Bar Txoko", 1000)
    factura_b = Factura("SA-010", "Bar Txoko", 1000)

    print(factura_a == factura_b)  # ¿mismos datos?
    print(factura_a is factura_b)

    total_facturas = 0
    num_grandes = 0
    for factura in facturas:
        total_facturas += factura.total()
        if factura.es_grande():
            num_grandes += 1
    print(f"Total facturado: {total_facturas:.2f} €")
    print(f"Número de facturas grandes: {num_grandes}")

    try:
        factura5 = Factura("005", "Cliente E", -1200)
    except ValueError as e:
        print(e)

    print(facturas[1].es_grande(500))
