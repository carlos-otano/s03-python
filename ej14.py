import csv

from facturas_utils import convertir_importe, clasificar

with open("datos/facturas_sucias.csv", encoding="utf-8-sig", newline="") as f:
    total_facturado = 0
    n_descartadas = 0
    for fila in csv.DictReader(f, delimiter=";"):
        try:
            importe = convertir_importe(fila["importe"])

        except (ValueError, TypeError) as e:
            print(f"Error al procesar la fila {fila['numero']}: {e}")
            n_descartadas += 1
            continue
        estado = clasificar(importe)
        total_facturado += importe
        print(f"{fila['numero']} | {fila['cliente']} | {importe:.2f} € | {estado}")
    print(f"TOTAL: {total_facturado:.2f} €")
    print(f"Filas descartadas: {n_descartadas}")

    print(convertir_importe("1250.75"))
    print("1250.75".split("."))
    print("12.345.678,9".split(",")[0].split("."))
