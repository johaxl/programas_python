def ingresar_resultados(equipo1, equipo2):
    resultado = input(f"\tIngrese el resultado del partido entre el {equipo1} y el {equipo2} \n\tGanado\n\tG \n\tPerdido\n\tP \n\tEmpatado\n\tE\n\t>   ")
    if resultado.upper() == "G":
        return 1, 0, 0  
    elif resultado.upper() == "P":
        return 0, 1, 0  
    elif resultado.upper() == "E":
        return 0, 0, 1  
    else:
        print("Resultado inválido. Intente nuevamente.")
        return ingresar_resultados(equipo1, equipo2)
def calcular_puntos(partidos_ganados, partidos_perdidos, partidos_empatados):
    return partidos_ganados * 3 + partidos_empatados
equipos = ["Emelec","Aucas","Nacional","Liga de Quito"]
resultados = [[0, 0, 0] for _ in range(len(equipos))]
for i in range(len(equipos)):
    for j in range(i + 1, len(equipos)):
        partidos_ganados, partidos_perdidos, partidos_empatados = ingresar_resultados(equipos[i], equipos[j])
        resultados[i][0] += partidos_ganados  
        resultados[i][1] += partidos_perdidos  
        resultados[i][2] += partidos_empatados  
        resultados[j][0] += partidos_perdidos  
        resultados[j][1] += partidos_ganados  
        resultados[j][2] += partidos_empatados  
puntos = [calcular_puntos(r[0], r[1], r[2]) for r in resultados]
print("\t\tTabla de Resultados:")
print("{:<15}{:<15}{:<15}{:<15}{:<15}{:<15}".format("Equipos","N° Jugados","N° Perdidos ","N° Par. Empatados","N° Par. Ganados","Total de puntos"))
for i in range(len(equipos)):
    print("{:<15}{:<15}{:<15}{:<15}{:<15}".format(f"{equipos[i]}",f"{resultados[i][0]}",f"{resultados[i][1]}",f"{resultados[i][2]}",f"{puntos[i]}"))
ganador_index = puntos.index(max(puntos))
ganador = equipos[ganador_index]
print(ord(resultados))
