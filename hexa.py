def binario_a_hexadecimal(binario):
    decimal = int(binario, 2)
    hexadecimal = hex(decimal)[2:]  # [2:] para eliminar el prefijo "0x"
    return hexadecimal

# Ejemplo de uso
binario = input("Ingresa un número binario: ")
hexadecimal = binario_a_hexadecimal(binario)
print("El número hexadecimal equivalente es:", hexadecimal)
def octal_a_binario(octal):
    decimal = int(octal, 8)
    binario = bin(decimal)[2:]  # [2:] para eliminar el prefijo "0b"
    return binario

# Ejemplo de uso
octal = input("Ingresa un número octal: ")
binario = octal_a_binario(octal)
print("El número binario equivalente es:", binario)
