class Nodo():
    dato = None
    apuntador = None
    def __init__ (self, dato):
        self.dato = dato
        self.apuntador = None


def agregar_final(nodo_inicio, dato):
    nuevo_nodo = Nodo(dato)
    if(nodo_inicio == None):
        nodo_inicio = nuevo_nodo
        return nodo_inicio
    temp = nodo_inicio
    while temp.apuntador:
        temp = temp.apuntador
    temp.apuntador = nuevo_nodo
    return nodo_inicio


def agregar_inicio(nodo_inicio, dato):
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.apuntador = nodo_inicio
        return nuevo_nodo


def imprimir(nodo):
    while nodo!= None:
        print(nodo.dato)
        nodo = nodo.apuntador


def busqueda(nodo,buscar):
    while nodo!= None:
        if nodo.dato == buscar:
            return True
        nodo = nodo.apuntador
    return False


def eliminar(nodo,buscar):
    if nodo == None:
        return
    if nodo.dato == buscar:
        return nodo.apuntador
    temp = nodo
    while temp.apuntador != None:
        if temp.apuntador.dato ==  buscar:
            if temp.apuntador.apuntador != None:
                temp.apuntador = temp.apuntador.apuntador
            else:
                temp.apuntador = None
                return nodo
        temp = temp.apuntador
    return nodo


def inicio (nodo_inicio):
    return nodo_inicio


def final(nodo_inicio):
    temp = nodo_inicio
    while temp.apuntador:
        temp = temp.apuntador
    return temp
    

def main():
    lista = None
    lista = agregar_final(lista,"Fisica")
    lista = agregar_final(lista,"matematicas")
    lista = agregar_inicio(lista,"juan")
    imprimir(lista)
    """print(busqueda(lista,"Fisica"))
    print(busqueda(lista,"pedro"))"""
    eliminar(lista,"matematicas")
    imprimir(lista)
    print(inicio(lista).dato)
    print(final(lista).dato)

main()
