print("\t\t\tFactura de agua\n")
def fac():
    lista=[["Maria","Juan"],[1750625894,1745696180],[7896,1010]]
    med=[]
    pg=[]
    b=1
    print("1Nombre:     |N° de cedula:      |N° de medidor:   ")
    for n,c,cd in zip(lista[0],lista[1],lista[2]):
        print(f"{n}\t\t{c}\t\t{cd}")
    print("-------------------------------------------------")
    while(b==1):
        print("Nuevo socio:")
        print("Si")
        print("No")
        op=str(input("Ingrese:   "))
        if(op=="si"):
            x=input("Ingrese el nuevo usuario: ")
            while(x.isalpha()==False):
                x=input("Ingrese solo letras: ")
            lista[0].append(x)
            c=int(input("Ingrese la cedula del usuario: "))
            while(c>10000000000 or c<99999999):
                c=int(input("Cedula incorrecta ingrese de nuevo: "))
            lista[1].append(c)
            d=str(input("Domicilio: "))
            lista[2].append(d)
            cod=int(input("Ingrese el codio del medidor: "))
            while(cod>10000 or cod<999):
                cod=int(input("Ingrese un codigo correcto: "))
            lista[2].append(cod)
        if(op=="no"):
            b=b+1
    p=input("Ingrese que cliente desdea cobrar: ")
    while p not in(lista[0]):
        p=input("Ingrese un usuario que exista en la lista: ")
    lista[0].index(p)
    print()
    print("EL cliente que escojio es: ",p)
    r=int(input(f"Ingrese el consumo mensual de {p} en metros cubicos: "))
    while(r<0):
        r=int(input("El consumo no puede ser negativo: "))
    med.append(r)
    if(r<=15):
        tr=r*0.25
    if(r<=30 and r>15):
        tr=r*0.25
    if(r<=60)and(r>30):
        tr=r*0.25
    if(r<=100 and r>60):
        tr=r*0.25
    if(r<=300 and r>100):
        tr=r*0.25
    if(r<=2500 and r>300):
        tr=r*0.25
    if(r<=5000 and r>2500):
        tr=r*0.25
    if(r>5000):
        tr=r*1.50
    pg.append(round(tr,2))
    print()
    print()
    print("------------------------------------")
    print("\tFACTURA DE AGUA")
    print("------------------------------------")
    print()
    print("CLIENTE:",p)
    print()
    print("Cédula: ",lista[1][r])
    print("Nro. Medidor: ",lista[1])
    print("------------------------------------")
    print("ENERO - FEBRERO 2023")
    print("------------------------------------")
    print("SUBTOTAL:\t", tr)
    print("DESCUENTO:\t0.00")
    print("INTERES:\t0.00")
    print("IVA:\t0.00")
    print()
    print("EL VALOR A PAGAR ES:$",r)
    print("------------------------------------") 
    print("GRACIAS VUELVA EL OTRO MES")
    

fac()

