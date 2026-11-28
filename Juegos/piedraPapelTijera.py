import os
import random
import time
from getpass import getpass

os.system("")  # activa los colores en Windows
RESET = "\033[0m"
AMARILLO = "\033[93m"
CIAN = "\033[96m"
MAGENTA = "\033[95m"
VERDE = "\033[92m"
ROJO = "\033[91m"

# ----------------------------------------------------------- palabras --------
PIEDRA = """
██████╗ ██╗███████╗██████╗ ██████╗  █████╗
██╔══██╗██║██╔════╝██╔══██╗██╔══██╗██╔══██╗
██████╔╝██║█████╗  ██║  ██║██████╔╝███████║
██╔═══╝ ██║██╔══╝  ██║  ██║██╔══██╗██╔══██║
██║     ██║███████╗██████╔╝██║  ██║██║  ██║
╚═╝     ╚═╝╚══════╝╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝
"""

PAPEL = """
██████╗  █████╗ ██████╗ ███████╗██╗
██╔══██╗██╔══██╗██╔══██╗██╔════╝██║
██████╔╝███████║██████╔╝█████╗  ██║
██╔═══╝ ██╔══██║██╔═══╝ ██╔══╝  ██║
██║     ██║  ██║██║     ███████╗███████╗
╚═╝     ╚═╝  ╚═╝╚═╝     ╚══════╝╚══════╝
"""

TIJERA = """
████████╗██╗     ██╗███████╗██████╗  █████╗
╚══██╔══╝██║     ██║██╔════╝██╔══██╗██╔══██╗
   ██║   ██║     ██║█████╗  ██████╔╝███████║
   ██║   ██║██   ██║██╔══╝  ██╔══██╗██╔══██║
   ██║   ██║╚█████╔╝███████╗██║  ██║██║  ██║
   ╚═╝   ╚═╝ ╚════╝ ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝
"""

GANASTE = """
 ██████╗  █████╗ ███╗   ██╗ █████╗ ███████╗████████╗███████╗██╗
██╔════╝ ██╔══██╗████╗  ██║██╔══██╗██╔════╝╚══██╔══╝██╔════╝██║
██║  ███╗███████║██╔██╗ ██║███████║███████╗   ██║   █████╗  ██║
██║   ██║██╔══██║██║╚██╗██║██╔══██║╚════██║   ██║   ██╔══╝  ╚═╝
╚██████╔╝██║  ██║██║ ╚████║██║  ██║███████║   ██║   ███████╗██╗
 ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚══════╝╚═╝
"""

PERDISTE = """
██████╗ ███████╗██████╗ ██████╗ ██╗███████╗████████╗███████╗
██╔══██╗██╔════╝██╔══██╗██╔══██╗██║██╔════╝╚══██╔══╝██╔════╝
██████╔╝█████╗  ██████╔╝██║  ██║██║███████╗   ██║   █████╗
██╔═══╝ ██╔══╝  ██╔══██╗██║  ██║██║╚════██║   ██║   ██╔══╝
██║     ███████╗██║  ██║██████╔╝██║███████║   ██║   ███████╗
╚═╝     ╚══════╝╚═╝  ╚═╝╚═════╝ ╚═╝╚══════╝   ╚═╝   ╚══════╝
"""

EMPATE = """
███████╗███╗   ███╗██████╗  █████╗ ████████╗███████╗
██╔════╝████╗ ████║██╔══██╗██╔══██╗╚══██╔══╝██╔════╝
█████╗  ██╔████╔██║██████╔╝███████║   ██║   █████╗
██╔══╝  ██║╚██╔╝██║██╔═══╝ ██╔══██║   ██║   ██╔══╝
███████╗██║ ╚═╝ ██║██║     ██║  ██║   ██║   ███████╗
╚══════╝╚═╝     ╚═╝╚═╝     ╚═╝  ╚═╝   ╚═╝   ╚══════╝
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

# ----------------------------------------------------------- dibujos ---------
PUNO_IZQ = [
    "   _______    ",
    "  /  _____)   ",
    " |  (______)  ",
    " |  (______)  ",
    " |  (_____)   ",
    "  \\__(____)   ",
]

PUNO_DER = [
    "    _______   ",
    "   (_____  \\  ",
    "  (______)  | ",
    "  (______)  | ",
    "   (_____)  | ",
    "   (____)__/  ",
]

PIEDRA_DIBUJO = [
    "      _______       ",
    "   __/   .   \\__    ",
    "  /    .    .   \\   ",
    " |  .    ___     |  ",
    " |      /   \\  . |  ",
    "  \\__   \\___/  _/   ",
    "     \\_______/      ",
]

PAPEL_DIBUJO = [
    "  ______________    ",
    " |              |\\  ",
    " |  ~~~~~~~~~   |_\\ ",
    " |  ~~~~~~~~~~    | ",
    " |  ~~~~~~~~      | ",
    " |  ~~~~~~~~~~    | ",
    " |________________| ",
]

TIJERA_DIBUJO = [
    "   .--.             ",
    "  (    )      __..--",
    "   '--'.__..--      ",
    "        >===o       ",
    "   .--.'  ''--..__  ",
    "  (    )        ''--",
    "   '--'             ",
]

DIBUJOS = {"piedra": PIEDRA_DIBUJO, "papel": PAPEL_DIBUJO, "tijera": TIJERA_DIBUJO}
OPCIONES = {"1": "piedra", "2": "papel", "3": "tijera"}
GANA_A = {"piedra": "tijera", "papel": "piedra", "tijera": "papel"}


# ---------------------------------------------------------- funciones --------
def limpiar():
    os.system("cls" if os.name == "nt" else "clear")


def lado_a_lado(izq, der, centro=""):
    for i, (linea_izq, linea_der) in enumerate(zip(izq, der)): #recorre linia por linea de cada sibujo el izq y el der para imprimilos una al aldo del otro
        # espacio cambia si estamos en la linea del centro
        espacio = centro.center(12) if i == len(izq) // 2 else " " * 12 # "        >===o       " + "VS" +" |  .    ___     |  "
        print(CIAN + linea_izq + RESET + espacio + MAGENTA + linea_der + RESET)


def cuenta_regresiva():
    for palabra, color in [(PIEDRA, AMARILLO), (PAPEL, CIAN), (TIJERA, MAGENTA)]:
        for arriba in (True, False):  # los puños suben y bajan
            limpiar()
            print(color + palabra + RESET) #imprimimos la palabra piedra... papel... o tijera
            if not arriba:
                print("\n") # para que haga la ilucion de que sube y baja imprimimos un salto de linea
            lado_a_lado(PUNO_IZQ, PUNO_DER) # imprime un puño al lado del otro
            print(end="", flush=True)  # obliga a python a mostrar todo anetes de contianuar
            time.sleep(0.3)


def pedir_eleccion(mensaje, oculta=False):
    texto = mensaje + " [1] Piedra  [2] Papel  [3] Tijera: "
    while True:
        opcion = getpass(texto) if oculta else input(texto) # getpass, lo usamos como un unput pero con este no se ve lo que se escribe
        if opcion.strip() in OPCIONES: # stripe quita los espacios de mas por si acaso
            return OPCIONES[opcion.strip()]
        print("Opción no válida, escribe 1, 2 o 3.") # si la opcion no esta pues le vovlemos a preguntar


def jugar(contra_maquina):
    while True:
        limpiar()
        if contra_maquina:
            eleccion1 = pedir_eleccion("Tu turno.")
            eleccion2 = random.choice(["piedra", "papel", "tijera"])
        else:
            print("(Lo que escriban no se verá en pantalla)")
            eleccion1 = pedir_eleccion("Jugador 1, elige.", oculta=True) #oculta=True para que use getpass() y la eleccion no se vea
            eleccion2 = pedir_eleccion("Jugador 2, elige.", oculta=True)

        cuenta_regresiva()

        # Resultado
        if eleccion1 == eleccion2:
            palabra, color = EMPATE, AMARILLO
        elif GANA_A[eleccion1] == eleccion2:
            palabra, color = (GANASTE, VERDE) if contra_maquina else (JUGADOR_1, CIAN)
        else:
            palabra, color = (PERDISTE, ROJO) if contra_maquina else (JUGADOR_2, MAGENTA)

        limpiar()
        lado_a_lado(DIBUJOS[eleccion1], DIBUJOS[eleccion2], "VS")
        print(CIAN + eleccion1.upper().ljust(20) + RESET + "            " +
              MAGENTA + eleccion2.upper() + RESET)
        print(color + palabra + RESET)
        if not contra_maquina and eleccion1 != eleccion2:
            print(color + "¡GANA LA RONDA!" + RESET)

        if input("\n¿Otra ronda? (s/n): ").strip().lower() != "s":
            return


def jugarPiedraPapelTijer():
    while True:
        limpiar()
        print(AMARILLO + PIEDRA + RESET)
        print(CIAN + PAPEL + RESET)
        print(MAGENTA + TIJERA + RESET)
        print("[1] Contra la máquina")
        print("[2] Contra otro jugador")
        print("[3] Salir")
        opcion = input("Elige un modo: ").strip()
        if opcion == "1":
            jugar(contra_maquina=True)
        elif opcion == "2":
            jugar(contra_maquina=False)
        elif opcion == "3":
            print("¡Gracias por jugar!")
            break


if __name__ == "__main__":
    jugarPiedraPapelTijer()