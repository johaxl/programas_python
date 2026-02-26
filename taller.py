#Justin Alvarez, Johan Lozada, Jorge Medina, Anthony Morales
_pro = [[1,"Fuzetea", 0.65],[2,"Leche Tony", 0.85],[3,"PowerAde", 0.80],[4,"Fuzetea", 0.65],[5,"Nutela", 7.60],[6,"C. Club Six pack", 8.00],[7,"C. Heineken Six pack", 6.50], [8,"Monster", 3.00],[9,"Galleta oreo",0.60],[10,"Aceite Girasol 1L.", 4.40],[11,"Ruffles",2.30],[12,"Galletas de coco", 1.50],[13,"Whisky John Morris 750 ML", 14.60],[14,"D. Liquido", 2.00],[15,"Papel higenico", 1.00]]
_can = [["Cocacola", 500],["Tony", 300],["Cocacola", 150],["Cocacola", 500],["Ferrero", 100],["Club", 200],["Heineken", 50],["Hansen Natural Corporation", 100],["Nabisco",40],["La fabril",50],["Frito Lay", 500],["Nestle",206],["John Morris",100], ["Mayik",250],["Familia",500]]
print("\tGran Variedad\n")
print("Lista de Productos")
print("{:<30}{:<30}{:<30}{:<30}{:<30}".format("Codigo", "Producto", "C/U", "Proveedor", "Stock"))
for a, b in zip(_pro,_can):
    cod, pr, do = a
    prv, can = b
    print("{:<30}{:<30}{:<30}{:<30}{:<30}".format(f"{cod}", f"{pr}", f"$ {do}", f"{prv}", f"{can}"))
while True:
    print("¿Desea realizar una compra?")
    print("1.- Si")
    print("2.- No")
    op = int(input())
    while(op>2)or(op<1):
        op = int(input("\tIngrese una de las 2 opciones: "))
    if(op==1):
        print("\tIngrese sus datos\n")
        nom = input("Nombre: ")
        while(nom.isalpha() == False):
            nom = input("\tIngrese solo letras y sin espacios: ")
        ce = input("Ingrese la cedula: ")
        while(ce.isdigit() == False)or(len(ce)!= 10):
            if(ce.isdigit() == False):
                ce = input("\tIngrese solo numeros: ")
            elif(len(ce)!= 10):
                ce = input("\tIngrese solo 10 digitos: ")
        dic = input("Direccion: ")
        while(dic.isalpha() == False):
            dic = input("\tIngrese solo letras y sin espacios: ")
        to = []
        pro_sell = []
        print("\t¿Que desea comprar?\n")
        for i in range(15):
            print(f"¿Cuantos productos de {_pro[i][1]} desea comprar?")
            x = int(input())
            while(x > _can[i][1]):
                x = int(input("\tNo hay suficiente stock, hable con el proveedor e ingrese otra cantidad: "))
            _can[i][1] = _can[i][1] - x
            pro_sell.append(x)
        print()
        print("\tFactura\n")
        print("Nombre: ", nom)
        print("Cedula: ", ce)
        print("Direccion: ", dic)
        print()
        print("{:<30}{:<30}{:<30}{:<30}".format("Producto", "Valor U.", "Cantidad", "Valor T."))
        for a, b,c in zip(pro_sell, _can, _pro):
            ven = a
            prv, can = b
            cod, pr, do = c
            if(ven != 0):
                print("{:<30}{:<30}{:<30}{:<30}".format(f"{pr}", f"$ {do}", f"{ven}", f"{round(do*ven,2)}"))
                to.append(round(do*ven,2))
        print()
        print("Total (sin IVA): ", round(sum(to),2))
        print()
        print("IVA: ", round(sum(to)*0.12,2))
        print()
        print("Total: ", round((sum(to)*0.12 + sum(to)),2))
        print()
    elif(op==2):
        print("El programa ha finalizado")
        print()
        print("La lista de los productos despues de las compras es")
        print()
        print("{:<30}{:<30}{:<30}{:<30}{:<30}".format("Codigo", "Producto", "C/U", "Proveedor", "Stock"))
        for a, b in zip(_pro,_can):
            cod, pr, do = a
            prv, can = b
            print("{:<30}{:<30}{:<30}{:<30}{:<30}".format(f"{cod}", f"{pr}", f"$ {do}", f"{prv}", f"{can}"))
        break

