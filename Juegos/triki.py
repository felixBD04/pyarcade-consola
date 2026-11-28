import os

os.system("")  # activa los colores en Windows
RESET = "\033[0m"
AMARILLO = "\033[93m"
CIAN = "\033[96m"
MAGENTA = "\033[95m"
GRIS = "\033[90m"

# ----------------------------------------------------------- palabras --------
TRIKI = """
████████╗██████╗ ██╗██╗  ██╗██╗
╚══██╔══╝██╔══██╗██║██║ ██╔╝██║
   ██║   ██████╔╝██║█████╔╝ ██║
   ██║   ██╔══██╗██║██╔═██╗ ██║
   ██║   ██║  ██║██║██║  ██╗██║
   ╚═╝   ╚═╝  ╚═╝╚═╝╚═╝  ╚═╝╚═╝
"""

JUGADOR_1 = """
     ██╗██╗   ██╗ ██████╗  █████╗ ██████╗  ██████╗ ██████╗      ██╗
     ██║██║   ██║██╔════╝ ██╔══██╗██╔══██╗██╔═══██╗██╔══██╗    ███║
     ██║██║   ██║██║  ███╗███████║██║  ██║██║   ██║██████╔╝    ╚██║
██   ██║██║   ██║██║   ██║██╔══██║██║  ██║██║   ██║██╔══██╗     ██║
╚█████╔╝╚██████╔╝╚██████╔╝██║  ██║██████╔╝╚██████╔╝██║  ██║     ██║
 ╚════╝  ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝  ╚═════╝ ╚═╝  ╚═╝     ╚═╝
"""

JUGADOR_2 = """
     ██╗██╗   ██╗ ██████╗  █████╗ ██████╗  ██████╗ ██████╗     ██████╗
     ██║██║   ██║██╔════╝ ██╔══██╗██╔══██╗██╔═══██╗██╔══██╗    ╚════██╗
     ██║██║   ██║██║  ███╗███████║██║  ██║██║   ██║██████╔╝     █████╔╝
██   ██║██║   ██║██║   ██║██╔══██║██║  ██║██║   ██║██╔══██╗    ██╔═══╝
╚█████╔╝╚██████╔╝╚██████╔╝██║  ██║██████╔╝╚██████╔╝██║  ██║    ███████╗
 ╚════╝  ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝  ╚═════╝ ╚═╝  ╚═╝    ╚══════╝
"""

EMPATE = """
███████╗███╗   ███╗██████╗  █████╗ ████████╗███████╗
██╔════╝████╗ ████║██╔══██╗██╔══██╗╚══██╔══╝██╔════╝
█████╗  ██╔████╔██║██████╔╝███████║   ██║   █████╗
██╔══╝  ██║╚██╔╝██║██╔═══╝ ██╔══██║   ██║   ██╔══╝
███████╗██║ ╚═╝ ██║██║     ██║  ██║   ██║   ███████╗
╚══════╝╚═╝     ╚═╝╚═╝     ╚═╝  ╚═╝   ╚═╝   ╚══════╝
"""

# ----------------------------------------------------------- dibujos ---------
DIBUJO_O = [
    "  .-.  ",
    " (   ) ",
    "  '-'  ",
]

DIBUJO_X = [
    "  \\ /  ",
    "   X   ",
    "  / \\  ",
]

# Posición del teclado numérico -> casilla del tablero
#   7 8 9        0 1 2
#   4 5 6   ->   3 4 5
#   1 2 3        6 7 8
CASILLAS = {7: 0, 8: 1, 9: 2, 4: 3, 5: 4, 6: 5, 1: 6, 2: 7, 3: 8}
NUMERO_DE_CASILLA = {casilla: numero for numero, casilla in CASILLAS.items()} #voltea cada pareja, así que queda {0: 7, 1: 8, 2: 9, ...}

LINEAS_GANADORAS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # filas
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columnas
    (0, 4, 8), (2, 4, 6),             # diagonales
]


# ---------------------------------------------------------- funciones --------
def limpiar():
    os.system("cls" if os.name == "nt" else "clear")

#pasa de X --->
# \\ /  
#   X   
#  / \\ 

def dibujo_casilla(tablero, casilla):
    if tablero[casilla] == "O":
        return [CIAN + fila + RESET for fila in DIBUJO_O]
    if tablero[casilla] == "X":
        return [MAGENTA + fila + RESET for fila in DIBUJO_X]
    # Casilla vacía: muestra su número del teclado en gris
    numero = str(NUMERO_DE_CASILLA[casilla]) # para poder concatenarlo
    return ["       ", GRIS + numero.center(7) + RESET, "       "] # como esta vacio solo devuleve las tres lineas vacias con el numero en el centro


def imprimir_tablero(tablero):
    for fila in (0, 3, 6): # los primero 3 los siguiente 3 y asi
        izq = dibujo_casilla(tablero, fila) # nos retorna la lista con la x la O o el numero de la casilla
        medio = dibujo_casilla(tablero, fila + 1)
        der = dibujo_casilla(tablero, fila + 2)
        for i in range(3): # ya con la lista imprmimos a cada elemento separado por un |
            print(izq[i] + "│" + medio[i] + "│" + der[i])
        if fila < 6: # para que no lo imprima al final tambien
            print("───────┼───────┼───────")


def verificar_ganador(tablero):
    for a, b, c in LINEAS_GANADORAS:
        if tablero[a] != " " and tablero[a] == tablero[b] == tablero[c]:
            return True
    return False


def pedir_posicion(tablero):
    while True:
        opcion = input("Elige una casilla (1-9): ").strip() # para quitar lo espacios
        if not opcion.isdigit() or int(opcion) not in CASILLAS: # traducido: si no es un numero o el numero no esta en casillas entonces repetir pregunta
            print("Escribe un número del 1 al 9.")
        elif tablero[CASILLAS[int(opcion)]] != " ": # revisa que la casilla elegida no este llena
            print("Esa casilla ya está ocupada, elige otra.")
        else:
            return CASILLAS[int(opcion)]


def pantalla(tablero):
    limpiar()
    print(AMARILLO + TRIKI + RESET)
    imprimir_tablero(tablero)
    print()


def jugar():
    tablero = [" "] * 9
    jugadores = [("Jugador 1", "O", CIAN, JUGADOR_1),
                 ("Jugador 2", "X", MAGENTA, JUGADOR_2)]

    for turno in range(9):
        nombre, simbolo, color, palabra = jugadores[turno % 2]
        pantalla(tablero)
        print(color + f"Turno de {nombre} ({simbolo})" + RESET)
        tablero[pedir_posicion(tablero)] = simbolo

        if verificar_ganador(tablero):
            pantalla(tablero)
            print(color + palabra + RESET)
            print(color + "¡GANA LA PARTIDA!" + RESET)
            return

    pantalla(tablero)
    print(AMARILLO + EMPATE + RESET)


def jugarTriki():
    while True:
        limpiar()
        print(AMARILLO + TRIKI + RESET)
        print("Juega con el teclado numérico: cada número es una casilla.")
        print()
        print(GRIS + " 7 │ 8 │ 9")
        print("───┼───┼───")
        print(" 4 │ 5 │ 6")
        print("───┼───┼───")
        print(" 1 │ 2 │ 3" + RESET)
        print()
        print(CIAN + "Jugador 1: O" + RESET + "    " + MAGENTA + "Jugador 2: X" + RESET)
        input("\nPresiona Enter para empezar...")

        jugar()

        if input("\n¿Otra partida? (s/n): ").strip().lower() != "s":
            print("¡Gracias por jugar!")
            break


if __name__ == "__main__":
    jugarTriki()