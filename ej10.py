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


importes_texto = [factura["importe"] for factura in facturas]
print(importes_texto)  # ['1.250,75', '320,00', '4.980,10', '89,90', '1.000,00']

numeros = [factura["numero"] for factura in facturas]
print(numeros)

importes_valor = [convertir_importe(factura["importe"]) for factura in facturas]
print(importes_valor)

grandes = [
    factura["numero"]
    for factura in facturas
    if convertir_importe(factura["importe"]) > 1000
]
print(grandes)

talleres = [
    convertir_importe(factura["importe"])
    for factura in facturas
    if factura["cliente"] == "Talleres Iruña"
]

print(talleres)

total = sum(importes_valor)
print(total)

n_facturas = len(facturas)
print(n_facturas)

media = total / n_facturas
print(media)

clientes = {factura["cliente"] for factura in facturas}
print(clientes)
