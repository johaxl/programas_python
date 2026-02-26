"""Acta de matrimonio
1.-| Esposo | Edad | Estado | Esposa | Edad | Estado | Autorizacion | Matrimonio | """
no=[]
ed=[]
ec=["Soltero","Divorciado","Casado","Viudo"]
aut=[]
no1=[]
ed1=[]
ec1=["Soltera","Divorciada","Casada","Viuda"]
aut1=[]
n=int(input("Cuantas actas de matrimonio desea realizar ¿?:   "))
while(n>10 or n<=0):
    n=int(input("Ingrese correctamente   "))
print("▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰")
for i in range(n):
    print(f"\t\t\tActa N° {i+1}")
    x=input("Ingrese el Nombre del novio:   ")
    while(x.isalpha()==False):
        x=input("Solo letras:   ")
    no.append(x)
    y=int(input("\t\t\tEdad:   "))
    while(y>99 or y<10):
        y=int(input("\t\t\tEdad correctamente:   "))
    if(y<18):
        r=input("Usted es menor de edad debe ingresar una autorizacion ¿Si o No?:   ")
        while(r.isalpha()==False):
            r=input("Solo letras ¿Si o No?:   ")
        if(r=="Si"):
            print("Usted si autoriza")
        aut.append(r)
        if(r=="No"):
            print("Usted no autoriza")
        aut1.append(r)
    ed.append(y)
    op=input("Ingrese su estado civil:   ")
    while op not in(ec):
        op=input("Ingrese segun su estado civil:   ")
    ec.append(op)
print("▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰")
for i in range(n):
    q=input("Ingrese el Nombre de la novia:   ")
    while(q.isalpha()==False):
        q=input("Solo letras:   ")
    no1.append(q)
    w=int(input("\t\t\tEdad:   "))
    while(w>99 or w<10):
        w=int(input("\t\t\tEdad correctamente:   "))
    if(w<18):
        r=input("Usted es menor de edad debe ingresar una autorizacion ¿Si o No?:   ")
        while(r.isalpha()==False):
            r=input("Solo letras ¿Si o No?:   ")
        if(r=="Si"):
            print("Usted si autoriza")
            print("▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰")
        aut.append(r)
        if(r=="No"):
            print("Usted no autoriza")
            print("▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰")
        aut1.append(r)
    ed1.append(w)
    op1=input("Ingrese su estado civil:   ")
    while op1 not in(ec1):
        op1=input("Ingrese segun su estado civil:   ")
    ec1.append(op1)
print("▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰")
print("\t\t\t\t\tActa de matrimonio :)")
print("|Esposo\t\t|Edad\t\t|Estado\t\t|Esposa\t\t|Edad\t\t|Estado\t\t|Autorizacion\t\t|Matrimonio")
if(ed[i]<18 or ed1[i]<18):
    if(r=="Si" and ec[i]!="Casado" and ec1[i]!="Casado"):
        print(f"|{no[i]}\t\t|{ed[i]}\t\t|{ec[i]}\t|{no1[i]}\t\t|{ed1[i]}\t\t|{ec1[i]}\t|Si\t\t\t|Si")
    if(r=="No" or ec[i]=="Casado" or ec1[i]=="Casado"):
        print(f"|{no[i]}\t\t|{ed[i]}\t\t|{ec[i]}\t|{no1[i]}\t\t|{ed1[i]}\t\t|{ec1[i]}\t|No\t\t\t|No")
if(ed[i]>=18 and ed1[i]>=18):
    if(ec[i]!="Casado" and ec1[i]!="Casado"):
        print(f"|{no[i]}\t\t|{ed[i]}\t\t|{ec[i]}\t|{no1[i]}\t\t|{ed1[i]}\t\t|{ec1[i]}\t|Si\t\t\t|Si")
    if(ec[i]=="Casado" or ec1[i]=="Casado"):
        print(f"|{no[i]}\t\t|{ed[i]}\t\t|{ec[i]}\t|{no1[i]}\t\t|{ed1[i]}\t\t|{ec1[i]}\t\t\t|No")
