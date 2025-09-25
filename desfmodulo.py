def get_int(mensaje: str, mensaje_error: str, minimo: int, maximo: int, reintentos: int) -> int | None:
    while reintentos != 0:
        print(mensaje)
        numero = int(input())
        
        if minimo <= numero <= maximo:
                return numero
        print(mensaje_error)
        reintentos -= 1
    return None
def get_float(mensaje: str, mensaje_error: str, minimo: float, maximo: float, reintentos: int) -> float | None:
    
    while reintentos != 0:
        print(mensaje)
        
        numero_flotante = float(input("Inrese el numero"))
        
        if minimo <= numero_flotante <= maximo:
            return numero_flotante
        print(mensaje_error)
        reintentos -= 1
    return None


def get_string(mensaje: str, mensaje_error: str, minimo: int, maximo: int, reintentos: int) -> str | None:
    while reintentos !=0:
        print(mensaje)
        stringingres = input("Ingrese la cadena aqui")
    
    if minimo <= len(stringingres) <= maximo:
        return stringingres
    
    print(mensaje_error)
    reintentos -= 1


