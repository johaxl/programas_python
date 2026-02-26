import networkx as nx
import matplotlib.pyplot as plt
print("\n\tJohan Lozada\n\tDescargar e instalar las librerias por el CMD\n\tpara poderlo usar :)")
while True:
    print("\n\t1.- Grafos\n\t2.- Ordemamineto por Inserccion\n\t3.- Salir")
    while True:
        try:
            op = int(input("\n\tIngrese el opcion que desea\n\t>  "))
            while(op > 3 or op <1):
                op = int(input("\n\tERROR\n\tIngrese nuevamente\n\t>   "))
        except:
            print("\n\tIngreso alguna letra")
        else:
            break
    if(op == 1):
        mate_dis = nx.Graph()
        mate_dis.add_nodes_from(["A", "B", "C", "D", "E", "F", "G", "H", "I"])
        mate_dis.add_edges_from([
            ("A", "B"),
            ("A", "C"),
            ("B", "E"),
            ("E", "G"),
            ("G", "I"),
            ("B", "D"),
            ("D", "H"),
            ("H", "I"),
            ("D", "F"),
            ("F", "H"),
            ("C", "F"),
            ("F", "I"),
        ])

        coo = {
            "A": (0, 2),
            "B": (1, 3),
            "C": (1, 0.5),
            "D": (2, 2),
            "E": (3, 3),
            "F": (3, 0.5),
            "G": (5, 3),
            "H": (4, 2),
            "I": (6, 2)
        }
        plt.ion()
        fig, ax = plt.subplots()

        nx.draw_networkx_nodes(mate_dis, coo, ax=ax)
        nx.draw_networkx_edges(mate_dis, coo, ax=ax)
        nx.draw_networkx_labels(mate_dis, coo, ax=ax)
        ax.set_xlim([-1, 7])
        ax.set_ylim([-1, 7])
        plt.show()

        for a, v in mate_dis.edges():
            num_aris = int(input(f"\n\tIngrese el valor de los nudos de {a} a {v}:\n\t>   "))
            mate_dis[a][v]["weight"] = num_aris
            nx.draw_networkx_nodes(mate_dis, coo, ax=ax)
            nx.draw_networkx_edges(mate_dis, coo, ax=ax)
            nx.draw_networkx_labels(mate_dis, coo, ax=ax)
            nx.draw_networkx_edge_labels(mate_dis, coo, edge_labels=nx.get_edge_attributes(mate_dis, "weight"), ax=ax)
            ax.set_xlim([-1, 7])
            ax.set_ylim([-1, 7])
            plt.draw()
            plt.pause(0.1)

        x = nx.dijkstra_path(mate_dis, "A", "I")
        print("\n\tEl camino más corto es:")
        print("\n\t", ",".join(w for w in x))

        plt.show()
        plt.ioff()
    elif(op == 2):
        def insertion_sort(arr):
            for i in range(1, len(arr)):
                key = arr[i]
                j = i - 1
                while j >= 0 and arr[j] > key:
                    arr[j + 1] = arr[j]
                    j -= 1
                arr[j + 1] = key
                print(f"\n\t{arr}") 
        lista = input("\n\tIngresa la lista de números separados por espacios\n\t> ").split()
        lista = [int(num) for num in lista]
        print("\n\tLista inicial:", lista)
        insertion_sort(lista)
        print("\n\tLista ordenada:", lista)
    elif(op == 3):
        print("\n\tRecuerda que si puedes imaginarlo, puedes programarlo :)")
        print("\n\tGracias por usar el programa")
        break



    

