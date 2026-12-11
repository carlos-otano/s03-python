from facturas_utils import convertir_importe, clasificar

facturas = [
    {"numero": "SA-001", "cliente": "Talleres Iruña", "importe": "1.250,75"},
    {"numero": "SA-002", "cliente": "Bar Txoko", "importe": "320,00"},
    {"numero": "SA-003", "cliente": "Clínica Ficticia Txantrea", "importe": "4.980,10"},
    {"numero": "SA-004", "cliente": "Panadería Ezkaba", "importe": "89,90"},
    {"numero": "SA-005", "cliente": "Talleres Iruña", "importe": "1.000,00"},
]

for factura in facturas:
    importe = convertir_importe(factura["importe"])
    estado = clasificar(importe)

    print(f"{factura['numero']} | {factura['cliente']} | {importe:.2f} € | {estado}")
