banco = {
    "Nombre del banco":"Banco del Pacifico",
    "Direccion": "Calle Vicente Rocafuerte",
    "Deposito Base":10,
    "Numero de clientes":6
}
for i in banco:
    print(f"\n\t{i}: {banco[i]}")
print("\n\t")
clien = ["Juan","Maria","Pedro"]
cod_clien = [101, 102, 103]
saldo = [200, 800, 1000]
print("\t\tCodigo\t\tNombre\t\tSaldo")
for q,w,r in zip(cod_clien, clien, saldo):
    print(f"\t\t{q}\t\t{w}\t\t{r}")
def calcular_porcentaje(deposito):
    if deposito <= 1000:
        return 0.01
    else:
        return 0.02

while True:
    print("\n\t1. Ingresar nuevo cliente\n\t2. Consultar cliente existente\n\t3. Salir")
    while True:
        try:
            opcion = int(input("\n\tIngrese la opción deseada:\n\t>   "))
            while(opcion>3 or opcion<1):
                opcion = int(input("\n\tIngrese solo numeros\n\t>  "))
        except:
            print("\n\tIngreso mal")
        else:
            break
    if (opcion == 1):
        print("\n\tIngrese los datos del nuevo cliente")
        while True:
            try:
                codigo_cliente = int(input("\n\tCódigo del cliente:\n\t> "))
                while(codigo_cliente>999 or codigo_cliente<99):
                    codigo_cliente = int(input("\n\tCódigo del cliente solo en numeros:\n\t> "))
                cod_clien.append(codigo_cliente)
            except:
                print("\n\tIngreso mal")
            else:
                break
        nombre_cliente = input("\n\tNombre del cliente:\n\t>  ")
        while(nombre_cliente.isalpha()==False):
            nombre_cliente = input("\n\tNombre del cliente:\n\tSolo letras\n\t>  ")
        clien.append(nombre_cliente)
        while True:
            try:
                deposito_inicial = float(input("\n\tDepósito Inicial (no mayor a $100):\n\t> "))
                while(deposito_inicial>100 or deposito_inicial<0):
                    deposito_inicial = float(input("\n\tERROR\n\tIngreso mal:\n\t> "))
                saldo.append(deposito_inicial)
            except:
                 print("\n\tIngreso mal")
            else:
                break
        deposito = banco['Deposito Base']
        saldo_inicial = deposito_inicial + (deposito_inicial * calcular_porcentaje(deposito_inicial))

        nuevo_cliente = {
            "codigo_cliente": codigo_cliente,
            "nombre_cliente": nombre_cliente,
            "deposito_inicial": deposito_inicial,
            "deposito": deposito,
            "saldo_inicial": saldo_inicial,
            "retiro": "-",
            "saldo_actual": "-",
            "saldo_final": "-"
        }
        for i in nuevo_cliente:
            print(f"\n\t{i}: {nuevo_cliente[i]}")
        print("\n\t")
    elif (opcion == 2):
        codigo_cliente = int(input("\n\tIngrese el código del cliente:\n\t> "))
        while codigo_cliente not in cod_clien:
            codigo_cliente = int(input("\n\tIngrese correctamente:\n\t> "))
        while True:
            try:
                depositar = int(input(f"\n\tIngrese la canditad que desea depositar Sr. cliente {clien[cod_clien.index(codigo_cliente)]}"))
                while(depositar>9999999 or depositar<0):
                    depositar = int(input(f"Ingrese la canditad corectmanete"))



    elif opcion == "3":
        print("¡Hasta luego!")
        break
