def convertir_importe(texto):
    if not isinstance(texto, str):
        raise TypeError(
            f"El importe debe ser una cadena de texto, recibí {type(texto).__name__}"
        )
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
    print(convertir_importe("12.345.678,9"))  # prueba rápida
    print(clasificar(1500))
    print(clasificar(320))
    print(clasificar(50))
