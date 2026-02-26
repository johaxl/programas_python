import time as t
def metodos():
    while True:
        lista=[]
        n=int(input("Ingrese la cantidad de elementos que desea ingresar: "))
        while(n<0):
            n=int(input("Ingrese una cantidad positiva: "))
        for i in range (n):
            x=int(input(f"Ingrese el elemento {i+1}: "))
            lista.append(x)
        print("\t+-------------------------------------------------+")
        print("\t|Su lista es",lista,)
        print("\t+-------------------------------------------------+")
        print("\tMENU\n\t1.-append\n\t2.-insert\n\t3.-count\n\t4.-pop\n\t5.-Volver al menu principal")
        op=int(input("\tIngrese su opcion:\n\t> "))
        while(op<1 or op>5):
            op=int(input("\tIngrese su opcion correcta:\n\t> "))
        if(op==1):
            y=int(input("\tIngrese el elemento que desea agregar a la lista: "))
            while(y<0):
                y=int(input("\t\tIngrese un elemento positiva: "))
            lista.append(y)
            print("\t",lista)
        if(op==2):
            p=int(input(f"\tIngrese la posicion del elemento {n}: "))
            while(p>len(lista))or(p<0):
                p=int(input(f"\t\tEscoja una posicion entre 0-{len(lista)}: "))
            u=int(input("\tIngrese el elemento que desea ingresar a la lista: "))
            while(u<0):
                 u=int(input("\t\tIngrese un elemento positivo: "))   
            lista.insert(p, u)
            print("\t", lista)
        if(op==3):
            y=int(input("\tIngrese el elemento que desea contar: "))
            while(y not in lista):
                y=int(input("\t\tIngrese el elemento que se encuentre en la lista: "))
            print("\tEl numero se repite:",lista.count(y),"veces")
        if(op==4):
            y=int(input("\tIngrese la posicion del numero que desea borrar:\n\t(LA LISTA INICIA EN 0) "))
            while(y>len(lista)-1)or(y<0):
                y=int(input(f"\t\tEscoja una posicion entre 0-{len(lista)-1}: "))
            lista.pop(y)
            print("\t",lista)
        if(op==5):
            print("Gracias por usar el programa")
            break
def promedio():
    while True:
        acum=0
        cont=0
        lista=[]
        n=int(input("Ingrese el tamaño de la lista: "))
        while(n>10)or(n<1):
            n=int(input("\tIngrese el tamaño de la lista de 1-10: "))
        for i in range(n):
            x=int(input(f"Ingrese el numero {i+1} de la lista: "))
            if(i%2==0):
                acum=acum+x
                cont=cont+1
        print("El promedio de las posiciones pares es: ", (acum/cont))
        print("¿Desea seguir en este programa?")
        print("1.- Si")
        print("2.- No")
        op=int(input("Ingrese la opcion: "))
        while(op<1 or op>5):
            op=int(input("\tIngrese su opcion correcta:\n\t> "))
        if(op==2):
            break
def conversion ():
    while True:
        lista2=[]
        dm1=[]
        cm1=[]
        mm1=[]
        for i in range(5):
            x=int(input("Ingrese el valor a transformar:\n\t\t>   "))
            while(x<0 or x>9999999999):
                x=int(input("\tNo puede ser negativo\n\t\tIngrese nuevamente\n\t\t>:  "))
            lista2.append(x)
            dm=x*1/0.1
            dm1.append(dm)
            cm=x*100/1
            cm1.append(cm)
            mm=x*1000/1
            mm1.append(mm)
        print()
        print("|---------------------------------------------------------------------------------------|")
        print("|\t\t\t\t\tLongitud\t\t\t\t\t|")
        print("|---------------------------------------------------------------------------------------|")
        print("|\tMetros\t|\tDecimetros\t|\tCentimetros\t|\tMilimetros\t|")
        print("|---------------------------------------------------------------------------------------|")
        for m,d,c,mm in zip(lista2,dm1,cm1,mm1):
            print(f"|\t{m}\t\t|\t{d}\t|\t{c}\t\t|\t\t{mm}\t|")
        print("|---------------------------------------------------------------------------------------|")
        print("¿Desea seguir en este programa?")
        print("1.- Si")
        print("2.- No")
        op=int(input("Ingrese la opcion: "))
        while(op<1 or op>5):
            op=int(input("\tIngrese su opcion correcta:\n\t> "))
        if(op==2):
            break
while True:
    print("Menu de opciones")
    print("1.- Metodos (append,insert,count,pop)")
    print("2.- Promedios")
    print("3.- Conversiones")
    print("4.- Salir")
    op1=int(input("Elija una opcion: "))
    while(op1>4)or(op1<1):
        op1=int(input("Elija una opcion entre 1-5: "))
    print ("Cargando",end=' ')
    for e in range (10):
        print (" • ", end=' ')
        t.sleep (0.10)
    print("")
    if(op1==1):
        metodos()
    elif(op1==2):
        promedio()
    elif(op1==3):
        conversion()
    elif(op1==4):
        print("Gracias por usar el programa")
        break
#Alvarez Justin
#Lozada Johan
#Medina Jorge
#Morales Anthony
