""" Realizar un diccionafrio de un libro con tres elementos definidos al
inicio; nombre; ISBN, y el autor del libro, decir al usuario que desea imprimir
el valor de la clave, modificar el contenido de una clave, agregar una nueva clave
con contenido por ultimo imprimimos (clave, valor o todo)"""
dato = dict(
        NOMBRE_LIBRO = 'LOS TRES CHANCHITOS',
        ISBN = 978-84-7864-765-1,
        AUTOR = 'Joseph Jacobs'
    )
while True:
    print("\n\tQue desea realizar\n\t1.- Imprimir los valores\n\t2.- Modificar algun valor\n\t3.- Agregar\n\t4.- Imprimir\n\t5.- Salir")
    while True:
        try:
            op = int(input("\n\tIngrese la opcion: \n\t>   "))
            while(op > 5 or op < 1):
                        op = int(input("\n\tIngrese la opcion:\n\tCORRECTAMENTE\n\t>   "))
        except ValueError:
            print("\n\tDIGITO MAL")
        else:
            break
    mini = 0
    if(op == 1):
        for i in dato:
            print(f"\n\t{mini + 1}.- {i}")
            mini = mini + 1
        x = input("\n\tIngrese la clave deseada:\n\t> ")
        while(x not in [d for d in dato.keys()]):
            if(x. upper() in [d. upper() for d in dato.keys()]):
                x = input("\n\tIngrese la clave segun como se presenta al inicio:\n\t> ")
            else:
                x = input("\n\tError\n\tIngrese nuevamnete:\n\t> ")
        print("\n\tUsted eligio esta clave:\n")
        print(f"\n\t{x}: {dato[x]}")
    elif(op == 2):
        for i in dato:
            print(f"\n\t{mini + 1}.- {i}")
            mini = mini + 1
        while True:
            try:
                x = input("\n\tIngrese la clave que desea modificar:\n\t>  ")
                while x not in dato:
                    x = input("\n\tIngrese la clave que desea modificar bien:\n\t> ")
            except ValueError:
                print("\n\tDigito mal.")
            else:
                break
        if x in dato:
            y = input("\n\tIngrese el nuevo valor:\n\t> ")
        dato[x] = y
        for i in dato:
            print(f"\n\t{i}: {dato[i]}")
    elif(op == 3):
        x = input("\n\tIngrese la nueva clave:\n\t>   ")
        print("\n\tDesea ingresar algun valor numerico\n\t1.- SI\n\t2.- NO")
        while True:
            try:
                c = int(input("\n\tIngrese la opcion:\n\t> "))
                while(c > 2) or (c < 1):
                    c = int(input("\n\tError\n\tIngrese correctamnete:\n\t> "))
            except ValueError:
                print("\n\tAlgo sali mal.")
            else:
                break
        if(c == 1):
            while True:
                try:
                    y = int(input(F"\n\tIngrese el valor numerico de la clave {x}:\n\t> "))
                except ValueError:
                    print("\n\tDigito mal el valor numerico.")
                else:
                    break
        elif(c == 2):
             y = input(f"\n\tIngrese el valor de la nueva clave {x}:\n\t>  ")
        dato[x] = y
        for i in dato:
            print(f"\n\t{i}: {dato[i]}")
    elif(op == 4):
        print("\n\tImprimir\n\t1.- Clave\n\t2.- Valor\n\t3.- Ambos")
        while True:
            try:
                a = int(input("\n\tIngrese la opcion que desea:\n\t>  "))
                while (a > 3) or (a < 1):
                    a = int(input("\n\tError\n\tIngrese corretamamente:\n\t> "))
            except:
                print("\n\tIngreso mal.")
            else:
                break
        print()
        if(a == 1):
            for a in dato:
                print(f"\n\t{a}")
        elif(a == 2):
            for x in dato:
                print(f"\n\t{dato[x]}")
        elif(a == 3):
            for k, v in dato.items():
                print(f"\n\t{k}: {v}")
    elif(op == 5):
        print("\n\tRecuerda que si puedes imaginarlo, puedes programarlo :)")
        print("\n\tGracias por usar el programa")
        break

