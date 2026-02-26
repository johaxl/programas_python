print("Clase")
_2do_asi_pro=[["Logica",10],["Calculo",9],["Fisica",5],["Epistemoligia",3],["Fundamentos",7],["Filosofia",5]]
_3ro_asi_pro=[["P. estructurada",7],["Ecuaciones",8],["Matematicas",6],["Tecnologia",3],["Investigacion",9],["Inv. B.D",8]]
porce=[]
print("{:<42}{:<12}".format("Segundo Ciclo", "Tercer Ciclo"))
print("{:<28}{:<14}{:<28}{:<24}".format("Asignatura", "Promedio","Asignatura", "Promedio"))
for a, b in zip(_2do_asi_pro,_3ro_asi_pro):
    _2do,_3ro=a
    _2do1,_3ro1=b
    print("{:<28}{:<14}{:<28}{:<24}".format(_2do,_3ro,_2do1,_3ro1))
for i in range (6):
    num=_2do_asi_pro[i][1]
    num1=_3ro_asi_pro[i][1]
    por=num1-num
    porce.append(10*por)
for i in range(6):
    if(porce[i]>0):
        print(f"En 3ro ciclo la materia {_3ro_asi[i]} aumento en un {porce[i]}% con respecto a la materia {_2do_asi[i]}")
    elif(porce[i]<0):
        print(f"En 3ro ciclo la materia {_3ro_asi[i]} bajo en un {-1*porce[i]}% con respecto a la materia {_2do_asi[i]}")
    elif(porce[i]==0):
        print(f"En 3ro ciclo la materia {_3ro_asi[i]} matuvo su promedio con respecto a la materia {_2do_asi[i]}")

for i in range(6):
    if(max(porce)==porce[i]):
        print(f"En 3ro ciclo la materia {_3ro_asi[i]} tuvo el mayor aumento de promedio con un {porce[i]}% con respecto a la materia {_2do_asi[i]}")

