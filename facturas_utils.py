def convertir_importe(texto):
    if not isinstance(texto, str):
        raise TypeError(
            f"El importe debe ser una cadena de texto, recibí {type(texto).__name__}"
        )
    parte_entera = texto.split(",")[0]
    grupos = parte_entera.split(".")
    for parte in grupos[1:]:
        if len(parte) != 3:
            raise ValueError(f"El importe no es correcto: {texto}")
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


if __name__ == "__main__":
    try:
        print(convertir_importe("1250.75"))
    except ValueError as e:
        print(f"Error: {e}")
    print(convertir_importe("12.345.678,9"))  # prueba rápida
    print(convertir_importe("980,00"))
    print(convertir_importe("1.000,00"))
    print(clasificar(1500))
    print(clasificar(320))
    print(clasificar(50))
