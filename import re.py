import re

def validar_numero(num):
    patron = "^[0-9]+$"
    return re.match(patron, num) is not None

x = "número"  # Supongamos que x es una variable definida previamente

num = input(f"\n\tIngrese el número de {x}\n\t>   ")
while validar_numero(num) == False or len(num) != 10:
    num = input("\n\tERROR\n\tIngrese otra vez\n\t>   ")
