import csv

from facturas_utils import convertir_importe, clasificar

facturas = [
    {"numero": "SA-001", "cliente": "Talleres Iruña", "importe": "1.250,75"},
    {"numero": "SA-002", "cliente": "Bar Txoko", "importe": "320,00"},
    {"numero": "SA-003", "cliente": "Clínica Ficticia Txantrea", "importe": "4.980,10"},
    {"numero": "SA-004", "cliente": "Panadería Ezkaba", "importe": "89,90"},
    {"numero": "SA-005", "cliente": "Talleres Iruña", "importe": "1.000,00"},
]

with open("datos/facturas.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(
        f, fieldnames=["numero", "cliente", "importe"], delimiter=";"
    )
    writer.writeheader()
    writer.writerows(facturas)

with open("datos/facturas.csv", encoding="utf-8-sig", newline="") as f:
    total_facturado = 0
    for fila in csv.DictReader(f, delimiter=";"):
        importe = convertir_importe(fila["importe"])
        estado = clasificar(importe)
        total_facturado += importe
        print(f"{fila['numero']} | {fila['cliente']} | {importe:.2f} € | {estado}")
    print(f"TOTAL: {total_facturado:.2f} €")
