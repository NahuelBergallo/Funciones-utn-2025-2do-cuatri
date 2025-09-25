def validate_number(mensaje_error: str, minimo: int, maximo: int, numeroingre: int):
    if minimo <= numeroingre <= maximo:
            return numeroingre
    print(mensaje_error)
    return None

def validate_length(mensaje_error: str, minimo: int, maximo: int,stringIngresado: str):
    if minimo <= len(stringIngresado) <= maximo:
        return stringIngresado
    print(mensaje_error)
    return None