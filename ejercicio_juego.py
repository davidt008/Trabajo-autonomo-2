import random  # sirve para que la computadora elija al azar

# 1er paso: pedir datos al jugador
nombre = input("Nombre del jugador: ")

# Lista de opciones validas del juego
opciones = ["piedra", "papel", "tijera"]

# Marcador inicial (aun falta terminar de usar bien esto)
puntos_jugador = 0
puntos_pc = 0



# 2do paso: bucle que repite la pregunta hasta que la opcion sea valida
jugador = ""
while jugador not in opciones:
    # strip() quita espacios y lower() pasa a minusculas
    jugador = input("Elige piedra, papel o tijera: ").strip().lower()

# La computadora elige una opcion al azar de la lista
computadora = random.choice(opciones)
print(nombre, "eligio:", jugador)
print("La computadora eligio:", computadora)



# 3er paso: condicionales para saber quien gana
if jugador == computadora:
    print("Empate")
elif jugador == "piedra" and computadora == "tijera":
    print("Ganaste,", nombre)
    puntos_jugador = puntos_jugador + 1
elif jugador == "papel" and computadora == "piedra":
    print("Ganaste,", nombre)
    puntos_jugador = puntos_jugador + 1
elif jugador == "tijera" and computadora == "papel":
    print("Ganaste,", nombre)
    puntos_jugador = puntos_jugador + 1
else:
    print("Perdiste, gana la computadora")
    puntos_pc = puntos_pc + 1


print("Puntos:", nombre, puntos_jugador, "- Computadora", puntos_pc)

# Que hace falta para que el programa este completo 
# hacer que se jueguen varias rondas
# mostrar ganador final
# preguntar si quiere volver a jugar
