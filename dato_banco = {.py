dato_banco = {
    "Banco":"Banco del Pacifico",
    "Direccion": "Calle Vicente Rocafuerte",
    "Deposito Base":10,
    "Numero de clientes":5
}
clien = []
cod_clien = []
for i in dato_banco:
    print(f"\n\t{i}: {dato_banco[i]}")
print("\n\t")
x = input("\n\tIngrese el nombre del cliente\n\t>  ")
while(x.isalpha()==False):
    x = input("\n\tIngresec correctamente\n\t>  ")
clien.append(x)


