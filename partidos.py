"""realizar un permita inicializar con 4 equipos de futbol  y Que me permita ingresar por teclado los datos y que me permita calcular
el campeon y el vicecampeon"""
def determinar_ganador(equipo1, equipo2):
    resultado = input(f"Ingrese el resultado del partido entre {equipo1} y {equipo2} (Ganado/G), (Perdido/P), o (Empatado/E): ")
    if resultado.upper() == "G":
        return equipo1, 3
    elif resultado.upper() == "P":
        return equipo2, 0
    elif resultado.upper() == "E":
        return "Empate", 1
    else:
        print("Resultado inválido. Intente nuevamente.")
        return determinar_ganador(equipo1, equipo2)

partidos = []
equipos = set()

while True:
    equipo1 = input("Ingrese el nombre del Equipo 1 ('Salir' para finalizar): ")
    if equipo1.lower() == 'salir':
        break

    if equipo1 in equipos:
        print("El equipo ya ha sido ingresado. Ingrese un nombre de equipo diferente.")
        continue

    equipo2 = input("Ingrese el nombre del Equipo 2: ")
    if equipo2 in equipos:
        print("El equipo ya ha sido ingresado. Ingrese un nombre de equipo diferente.")
        continue

    ganador, puntos = determinar_ganador(equipo1, equipo2)
    partidos.append((equipo1, equipo2, ganador, puntos))
    equipos.add(equipo1)
    equipos.add(equipo2)

print("\nLista de partidos y puntos:")
for partido in partidos:
    equipo1, equipo2, ganador, puntos = partido
    print(f"{equipo1} vs {equipo2} - Ganador: {ganador} - Puntos: {puntos}")

tabla_resultados = {}
for partido in partidos:
    equipo1, equipo2, ganador, puntos = partido
    if equipo1 not in tabla_resultados:
        tabla_resultados[equipo1] = 0
    if equipo2 not in tabla_resultados:
        tabla_resultados[equipo2] = 0

    tabla_resultados[ganador] += puntos

print("\nTabla de resultados:")
print("Equipo\t\tPuntos")
print("----------------------")
for equipo, puntos in tabla_resultados.items():
    print(f"{equipo}\t\t{puntos}")

