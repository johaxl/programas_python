import time as t
import re
print("\n\tConvertidor\n\tNombre:\n\tJohan Lozada\n\tMatematicas Discretas")
print ("\n\tCargando",end=' ')
for e in range (10):
    print (" • ", end=' ')
    t.sleep (0.10)
while True:
    print()
    print("\n\tEn que base se encuentra el numero\n\t------------------\n\t1.- Binario\n\t2.- Octal\n\t3.- Decimal\n\t4.- Hexadecimal\n\t5.- Salir\n\t------------------")
    op1 = int(input("\n\tIngrese la opcion que desea\n\t>  "))
    print ("\n\tCargando", end =' ')
    for e in range (10):
        print (" • ", end =' ')
        t.sleep (0.10)
    while(op1>5)or(op1<1):
        op1 = int(input("\n\tIngrese un valor correcto\n\t>  "))
    if(op1 == 5):
        print("\n\tRecuerda que si puedes imaginarlo, puedes programarlo :)")
        print("\n\tGracias por usar el programa")
        break
    print("\n\tA que base desea trasformar\n\t------------------\n\t1.- Binario\n\t2.- Octal\n\t3.- Decimal\n\t4.- Hexadecimal\n\t------------------")
    
    op2 = int(input("\n\tIngrese la opcion que desea\n\t>  "))
    print ("\n\tCargando", end = ' ')
    for e in range (10):
        print (" • ", end = ' ')
        t.sleep (0.10)
    while(op2>4)or(op2<1)or(op2 == op1):
        if(op2 == op1):
            op2 = int(input("\n\tERROR\n\tElija otra opcion\n\t>   "))
            print ("\n\tCargando",end = ' ')
            for e in range (10):
                print (" • ", end = ' ')
                t.sleep (0.10)
        elif((op2>4)or(op2<1)):
            print ("\n\tCargando",end = ' ')
            for e in range (10):
                print (" • ", end = ' ')
                t.sleep (0.10)
            op2 = int(input("\n\tIngrese correctamente\n\t>  "))
    print()
    if(op1 == 1):
        if(op2 == 2):
            while True:
                def binario_a_octal(binario):
                    decimal = int(binario, 2)
                    octal = ""
                    while decimal > 0:
                        residuo = decimal % 8
                        octal = str(residuo) + octal
                        decimal = decimal // 8
                    return octal
                def validar_bi(numero):
                    patron = "^[01]+$"
                    return re.match(patron, numero) is not None
                numero_binario = input("\n\tIngresa un número binario: ")
                while(validar_bi(numero_binario) == False):
                    numero_binario = input("\tIngrese un numero correcto en base binaria: ")
                    validar_bi(numero_binario)
                numero_octal = binario_a_octal(numero_binario)
                print(f"\tEl número octal de {numero_binario} es: {numero_octal}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
        if(op2 == 3):
            while True:
                def validar_binario(numero_binario):
                    patron = "^[01]+$"
                    return re.match(patron, numero_binario) is not None
                def numero_decimal1(numero_binario):
                    acum = 0
                    xd = 0
                    deci = numero_binario[::-1]
                    for i in deci:
                        decimal = int(i)
                        numero_decimal = decimal * 2**xd
                        acum = acum + numero_decimal
                        xd = xd + 1
                    return acum
                numero_binario = input("\n\tIngrese un numero binaria\n\t>   ")
                while(validar_binario(numero_binario) == False):
                    numero_binario = input("\tIngrese numeros solo en base binaria\n\t>  ")
                print(f"\tEl número decimal de {numero_binario} es: {numero_decimal1(numero_binario)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
        if(op2 == 4):
            while True:
                def validar_binario(numero_binario):
                    patron = "^[01]+$"
                    return re.match(patron, numero_binario) is not None
                def binario_a_hexadecimal(binario):
                    decimal = int(binario, 2)
                    hexadecimal = hex(decimal)[2:]
                    return hexadecimal
                numero_binario = input("\n\tIngrese un numero binaria\n\t>   ")
                while(validar_binario(numero_binario) == False):
                    numero_binario = input("\tIngrese numeros solo en base binaria\n\t>  ")
                print(f"\tEl número hexadecimal de {numero_binario} es: {binario_a_hexadecimal(numero_binario)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
    if(op1 == 2):
        if(op2 == 1):
            while True:
                def validar_octal(numero_octal):
                    patron = "^[01234567]+$"
                    return re.match(patron, numero_octal) is not None
                def octal_a_binario(numero_octal):
                    decimal = int(numero_octal, 8)
                    binario = bin(decimal)[2:]
                    return binario
                numero_oc = input("\n\tIngrese un numero octal\n\t>   ")
                while(validar_octal(numero_oc) == False):
                    numero_oc = input("\tIngrese numeros solo en base octal\n\t>  ")
                print(f"\tEl número binario de {numero_oc} es: {octal_a_binario(numero_oc)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
                
        if(op2 == 3):
            while True:
                def validar_octal(numero_octal):
                    patron = "^[01234567]+$"
                    return re.match(patron, numero_octal) is not None
                def numero_octal(numero_octal):
                    acum = 0
                    xd = 0
                    oc = numero_octal[::-1]
                    for i in oc:
                        octal = int(i)
                        numero_octal = octal * 8**xd
                        acum = acum + numero_octal
                        xd = xd + 1
                    return acum
                numero_oc = input("\n\tIngrese un numero octal\n\t>   ")
                while(validar_octal(numero_oc) == False):
                    numero_oc = input("\tIngrese numeros solo en base octal\n\t>  ")
                print(f"\tEl número decimal de {numero_oc} es: {numero_octal(numero_oc)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
        if(op2 == 4):
            while True:
                def validar_octal(numero_octal):
                    patron = "^[01234567]+$"
                    return re.match(patron, numero_octal) is not None
                def octal_a_hexadecimal(octal):
                    decimal = int(octal, 8)
                    hexadecimal = hex(decimal)[2:]
                    return hexadecimal
                numero_oc = input("\n\tIngrese un numero octal\n\t>   ")
                while(validar_octal(numero_oc) == False):
                    numero_oc = input("\tIngrese numeros solo en base octal\n\t>  ")
                print(f"\tEl número hexadecimal de {numero_oc} es: {octal_a_hexadecimal(numero_oc)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
    if(op1 == 3):
        if(op2 == 1):
            while True:
                def validar_decimal(numero_decimal):
                    patron = "^[0123456789]+$"
                    return re.match(patron, numero_decimal) is not None
                def decimal_a_binario(numero_deci):
                    binario = int(numero_deci)
                    binario1 = bin(binario)[2:]
                    return binario1
                numero_deci = input("\n\tIngresa un número decimal\n\t> ")
                while(validar_decimal(numero_deci) == False):
                    numero_deci = input("\tIngrese numeros solo en base decimal\n\t>  ")
                print(f"\tEl número binario de {numero_deci} es: {decimal_a_binario(numero_deci)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
        if(op2 == 2):
            while True:
                def validar_decimal(numero_decimal):
                    patron = "^[0123456789]+$"
                    return re.match(patron, numero_decimal) is not None
                def decimal_a_octal(numero_deci):
                    octal = int(numero_deci)
                    octal1 = oct(octal)[2:]
                    return octal1
                numero_deci = input("\n\tIngresa un número decimal\n\t> ")
                while(validar_decimal(numero_deci) == False):
                    numero_deci = input("\tIngrese numeros solo en base decimal\n\t>  ")
                print(f"\tEl número octal de {numero_deci} es: {decimal_a_octal(numero_deci)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
        if(op2 == 4):
            while True:
                def validar_decimal(numero_decimal):
                    patron = "^[0123456789]+$"
                    return re.match(patron, numero_decimal) is not None
                def decimal_a_hexadecimal(numero_decimal):
                    hexa = int(numero_decimal)
                    hexadecimal = hex(hexa)[2:]
                    return hexadecimal
                numero_decimal = input("\n\tIngrese un numero decimal\n\t>   ")
                while(validar_decimal(numero_decimal) == False):
                    numero_decimal = input("\tIngrese numeros solo en base decimal\n\t>  ")
                print(f"\tEl número hexadecimal de {numero_decimal} es: {decimal_a_hexadecimal(numero_decimal)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
    if(op1 == 4):
        if(op2 == 1):
            while True:
                def validar_hexadecimal(numero_hexadecimal):
                    patron = "^[0123456789ABCDEFabcdef]+$"
                    return re.match(patron, numero_hexadecimal) is not None
                def hexadecimal_a_binario(numero_hexadecimal):
                    decimal = int(numero_hexadecimal, 16)
                    binario = bin(decimal)[2:]
                    return binario
                numero_hexadecimal = input("\n\tIngrese un numero hexadecimal\n\t>   ")
                while(validar_hexadecimal(numero_hexadecimal) == False):
                    numero_hexadecimal = input("\tIngrese numeros solo en base hexadecimal\n\t>  ")
                print(f"\tEl número binario de {numero_hexadecimal} es: {hexadecimal_a_binario(numero_hexadecimal)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
        if(op2 == 2):
            while True:
                def validar_hexadecimal(numero_hexadecimal):
                    patron = "^[0123456789ABCDEFabcdef]+$"
                    return re.match(patron, numero_hexadecimal) is not None
                def hexadecimal_a_octal(numero_hexadecimal):
                    decimal = int(numero_hexadecimal, 16)
                    octal = oct(decimal)[2:]
                    return octal
                numero_hexadecimal = input("\n\tIngrese un numero hexadecimal\n\t>   ")
                while(validar_hexadecimal(numero_hexadecimal) == False):
                    numero_hexadecimal = input("\tIngrese numeros solo en base hexadecimal\n\t>  ")
                print(f"\tEl número octal de {numero_hexadecimal} es: {hexadecimal_a_octal(numero_hexadecimal)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break
                
        if(op2 == 3):
            while True:
                def validar_hexadecimal(numero_hexadecimal):
                    patron = "^[0123456789ABCDEFabcdef]+$"
                    return re.match(patron, numero_hexadecimal) is not None
                def hexadecimal_a_decimal(numero_hexadecimal):
                    decimal = int(numero_hexadecimal, 16)
                    return decimal
                numero_hexadecimal = input("\n\tIngrese un numero hexadecimal\n\t>   ")
                while(validar_hexadecimal(numero_hexadecimal) == False):
                    numero_hexadecimal = input("\tIngrese numeros solo en base hexadecimal\n\t>  ")
                print(f"\tEl número decimal de {numero_hexadecimal} es: {hexadecimal_a_decimal(numero_hexadecimal)}")
                op=int(input("\n\tDesea continuar introduciendo numeros digite 1 o 2\n\t1.- Si (Continuar)\n\t2.- No (Volver al menu principal)\n\t> "))
                while(op<1 or op>2):
                    op=int(input("\tIngrese su opcion correcta:\n\t> "))
                if(op==2):
                    break

            
