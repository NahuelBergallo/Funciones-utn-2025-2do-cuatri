from Validate import validate_length, validate_number

def get_int(mensaje: str, mensaje_error: str, minimo: int, maximo: int, reintentos: int) -> int | None: 
    
    while reintentos != 0: 
        print(mensaje) 
        numero = int(input())

        validado = validate_number(mensaje_error, minimo, maximo, numero)
        
        if validado != None:
            return numero
    reintentos -= 1
    return None

def get_float(mensaje: str, mensaje_error: str, minimo: float, maximo: float, reintentos: int) -> float | None:
    while reintentos != 0:
        print(mensaje)
        numero = float(input())

        validado = validate_number(mensaje_error, minimo, maximo, numero)
        if validado != None:
            return validado

        reintentos -= 1
    return None

def get_string(mensaje: str, mensaje_error: str, minimo: int, maximo: int, reintentos: int) -> str | None:
    while reintentos != 0:
        
        print(mensaje)
        stringingres = input("Ingrese la cadena aqui")

        validacion_string = validate_length(mensaje_error, minimo, maximo, stringingres )
        if validacion_string != None:
            return validacion_string

        reintentos -= 1
    return None
