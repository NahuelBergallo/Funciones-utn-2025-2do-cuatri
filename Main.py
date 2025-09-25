"""
Este ejemplo lo saque de Chat gpt ya que no se me ocurria ninguno
"""

from Input import get_int, get_float, get_string

edad = get_int("Ingrese su edad (0-120): ", "Error: valor inválido", 0, 120, 3)
print("Edad ingresada:", edad)

altura = get_float("Ingrese su altura (0.5 - 2.5): ", "Error: valor inválido", 0.5, 2.5, 3)
print("Altura ingresada:", altura)

nombre = get_string("Ingrese su nombre (3-10 caracteres): ", "Error: longitud inválida", 3, 10, 3)
print("Nombre ingresado:", nombre)