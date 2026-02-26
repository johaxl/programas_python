import re
def validar_bi(numero):
    patron = "^[01]+$"
    return re.match(patron, numero) is not None
x = input("Ingrese un numero en base binaria: ")
while(validar_bi(x) == False):
    x = input("Ingrese un numero correcto en base binaria: ")
    validar_bi(x)
print(x)
acum = 0
z = 0
e = x[::-1]
for i in e:
    w = int(i)
    y = w * 2**z
    acum = acum + y
    z = z + 1
print(acum)


