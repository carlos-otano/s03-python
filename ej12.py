from facturas_utils import convertir_importe, clasificar

facturas = [
    {"numero": "SA-001", "cliente": "Talleres Iruña", "importe": "1.250,75"},
    {"numero": "SA-002", "cliente": "Bar Txoko", "importe": "320,00"},
    {"numero": "SA-003", "cliente": "Clínica Ficticia Txantrea", "importe": "4.980,10"},
    {"numero": "SA-004", "cliente": "Panadería Ezkaba", "importe": "89,90"},
    {"numero": "SA-005", "cliente": "Talleres Iruña", "importe": "1.000,00"},
]

with open("datos/informe.txt", "w", encoding="utf-8") as f:
    total_facturado = 0
    for factura in facturas:
        importe = convertir_importe(factura["importe"])
        estado = clasificar(importe)
        total_facturado += importe

        f.write(
            f"{factura['numero']} | {factura['cliente']} | {importe:.2f} € | {estado}\n"
        )
    f.write(f"TOTAL: {total_facturado:.2f} €\n")

with open("datos/informe.txt", encoding="utf-8") as f:
    n_lineas = 0
    n_revisar = 0

    for linea in f:
        print(linea.strip())
        if "REVISAR" in linea:
            n_revisar += 1
        if linea.startswith("SA"):
            n_lineas += 1

    print(f"Líneas: {n_lineas} | A revisar: {n_revisar}")
