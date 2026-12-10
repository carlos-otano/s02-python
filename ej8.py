facturas = [
    {"numero": "SA-001", "cliente": "Talleres Iruña", "importe": "1.250,75"},
    {"numero": "SA-002", "cliente": "Bar Txoko", "importe": "320,00"},
    {"numero": "SA-003", "cliente": "Clínica Ficticia Txantrea", "importe": "4.980,10"},
    {"numero": "SA-004", "cliente": "Panadería Ezkaba", "importe": "89,90"},
    {"numero": "SA-005", "cliente": "Talleres Iruña", "importe": "1.000,00"},
]


def convertir_importe(texto):
    importe_limpio = texto.replace(".", "")
    importe_valor = float(importe_limpio.replace(",", "."))
    return importe_valor


def clasificar(importe):

    if importe > 1000:
        return "REVISAR"
    elif importe < 100:
        return "PEQUEÑA"
    else:
        return "OK"


def calcular_total(base, tipo_iva=0.21):
    return base + base * tipo_iva


totales_cliente = {}
total_facturado = 0
n_facturas = 0
n_revisar = 0

for factura in facturas:
    importe = convertir_importe(factura["importe"])
    estado = clasificar(importe)

    print(f"{factura['numero']} | {factura['cliente']} | {importe:.2f} € | {estado}")

    total_facturado += importe
    n_facturas += 1
    if estado == "REVISAR":
        n_revisar += 1

    cliente = factura["cliente"]

    if cliente in totales_cliente:
        totales_cliente[cliente] += importe
    else:
        totales_cliente[cliente] = importe

print(
    f"El total facturado es {total_facturado:.2f} €, el número de facturas son {n_facturas} y el número de facturas a revisar son {n_revisar}"
)

for cliente, total in totales_cliente.items():
    print(f"{cliente}: {total:.2f} €")

print(calcular_total(100))
print(calcular_total(100, 0.10))
