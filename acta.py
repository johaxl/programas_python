hom=[]
muj=[]
ed_h=[]
ed_m=[]
estado_h=[]
estado_m=[]
auto=[]
n=int(input("Cuantas actas ingresara: "))
while(n<=0)or(n>5):
	n=int(input("Ingrese de 1-5 actas: "))
for i in range(n):
	print("Acta: ", i+1)
	nom=input("Nombre del esposo: ")
	while(nom.isalpha()==False)or(len(nom)>6):
		if(nom.isalpha()==False):
			nom=input("\tIngrese solo caracteres: ")
		elif(len(nom)>6):
			nom=int(input("\tNombre con menos de 7 caracteres: "))
	hom.append(nom)
	ed=int(input("Ingrese la edad: "))
	while(ed>120)or(ed<=0):
		ed=int(input("\tIngrese una edad de 1-120 años: "))
	ed_h.append(ed)
	print("Estado")
	print("1. Soltero")
	print("2. Casado")
	print("3. Divorciado")
	op=int(input())
	while(op>3)or(op<1):
		op=int(input("\tEscoja una de las 3 opciones: "))
	if(op==1):
		estado_h.append("Soltero")
	elif(op==2):
		estado_h.append("Casado")
	elif(op==3):
		estado_h.append("Divorciado")
	nom1=input("Nombre de la esposa: ")
	while(nom1.isalpha()==False)or(len(nom1)>6):
		if(nom1.isalpha()==False):
			nom1=input("\tIngrese solo caracteres: ")
		elif(len(nom1)>6):
			nom1=int(input("Nombre con menos de 7 caracteres: "))
	muj.append(nom1)
	ed1=int(input("Ingrese la edad: "))
	while(ed1>120)or(ed1<=0):
		ed1=int(input("\tIngrese una edad de 1-120 años: "))
	ed_m.append(ed1)
	print("Estado")
	print("1. Soltero")
	print("2. Casado")
	print("3. Divorciado")
	op1=int(input())
	while(op1>3)or(op1<1):
		op1=int(input("\tEscoja una de las 3 opciones: "))
	if(op1==1):
		estado_m.append("Soltero")
	elif(op1==2):
		estado_m.append("Casado")
	elif(op1==3):
		estado_m.append("Divorciado")
for i in range(n):
	print("Acta: ", i+1)
	if(ed_h[i]<18)or(ed_m[i]<18):
		print("Tienen autorizacion")
		print("1. Si")
		print("2. No")
		op2=int(input())
		while(op2>3)or(op2<1):
			op2=int(input("\tIngrese 1 o 2: "))
		print("Esposo\tEdad\tEstado\tEsposa\tEdad\tEstado\tAutorizacion\tMatrimonio")
		if(op2==1)and((estado_h[i]!="Casado")and(estado_m[i]!="Casado")):
			print(f"{hom[i]}\t{ed_h[i]}\t{estado_h[i]}\t{muj[i]}\t{ed_m[i]}\t{estado_m[i]}\tSi\t\tSi")
		elif(op2==2)or((estado_h[i]=="Casado")or(estado_m[i]=="Casado")):
			print(f"{hom[i]}\t{ed_h[i]}\t{estado_h[i]}\t{muj[i]}\t{ed_m[i]}\t{estado_m[i]}\tNo\t\tNo")
	elif(ed_h[i]>=18)and(ed_m[i]>=18):
		print("Esposo\tEdad\tEstado\tEsposa\tEdad\tEstado\tMatrimonio")
		if(estado_h[i]!="Casado")and(estado_m[i]!="Casado"):
			print(f"{hom[i]}\t{ed_h[i]}\t{estado_h[i]}\t{muj[i]}\t{ed_m[i]}\t{estado_m[i]}\tSi")
		elif((estado_h[i]=="Casado")or(estado_m[i]=="Casado")):
			print(f"{hom[i]}\t{ed_h[i]}\t{estado_h[i]}\t{muj[i]}\t{ed_m[i]}\t{estado_m[i]}\tNo")
