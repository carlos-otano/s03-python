import csv
import json

from facturas_utils import convertir_importe, clasificar

facturas = []
with open("datos/facturas_sucias.csv", encoding="utf-8-sig", newline="") as f:
    for fila in csv.DictReader(f, delimiter=";"):
        try:
            fila["importe"] = convertir_importe(fila["importe"])
        except (ValueError, TypeError) as e:
            print(f"Error al procesar la fila {fila['numero']}: {e}")
            continue
        fila["estado"] = clasificar(fila["importe"])
        facturas.append(fila)
        print(
            f"{fila['numero']} | {fila['cliente']} | {fila['importe']:.2f} € | {fila['estado']}"
        )

with open("datos/facturas.json", "w", encoding="utf-8") as f:
    json.dump(facturas, f, ensure_ascii=False, indent=2)

with open("datos/facturas.json", encoding="utf-8") as f:
    facturas = json.load(f)
    total_facturado = sum(factura["importe"] for factura in facturas)
    print(f"TOTAL: {total_facturado:.2f} €")

respuestas = [
    '{"numero": "SA-010", "importe": 450.5}',
    '{"numero": "SA-011", "importe": 99.9',
    'Claro, aquí tienes la factura: {"numero": "SA-012"}',
]

for respuesta in respuestas:
    try:
        factura = json.loads(respuesta)
    except json.JSONDecodeError as e:
        print(f"Error al procesar la respuesta: {e}")
    else:
        print(f"Factura procesada: {factura['numero']} | {factura['importe']:.2f} €")
