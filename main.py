"""
PyArcade - Consola de juegos clásicos en la terminal.
Proyecto final de Introducción a Ciencias de la Computación.

Ejecutar desde la carpeta raíz del proyecto:
    python main.py
"""

import os

from Animaciones.inicio import animacion_inicio
from Animaciones.despedida import animacion_despedida
from Juegos.adivinar import jugarAdivinarNumero
# from juegos.piedra_papel_tijera import jugar_piedra_papel_tijera
# from juegos.ahorcado import jugar_ahorcado
from  Juegos.Buscaminas import jugarBuscaMinas

# ---------------------------------------------------------------------------
# Colores ANSI
# ---------------------------------------------------------------------------
RESET = "\033[0m"
NEGRITA = "\033[1m"
CIAN = "\033[96m"
AMARILLO = "\033[93m"
ROJO = "\033[91m"
GRIS = "\033[90m"

# ---------------------------------------------------------------------------
# Lista de juegos: (nombre que ve el usuario, función que lo ejecuta, dificultad 1-3)
# Si la función es None, el juego aparece en gris como "(pronto)".
# ---------------------------------------------------------------------------
JUEGOS = [
    ("Adivina el número", jugarAdivinarNumero, 1),
    ("Piedra, papel o tijera", None, 1),   # cambiar None por jugar_piedra_papel_tijera
    ("Ahorcado", None, 2),                 # cambiar None por jugar_ahorcado
    ("Triki", None, 2),
    ("Buscaminas", None, 3),
]

ANCHO_CAJA = 44  # ancho de la caja del menu


# ---------------------------------------------------------------------------
# Funciones para dibujar
# ---------------------------------------------------------------------------
def limpiar_pantalla():
    print("\033[H\033[J", end="")


def estrellas(dificultad):
    return "★" * dificultad + "☆" * (3 - dificultad) # si dificualtad = 2 entonces ★★☆


def linea_caja(texto="", color=""):
    """Dibuja una línea dentro del recuadro. El texto se rellena con espacios
    ANTES de ponerle color, para que el borde derecho quede alineado."""
    relleno = texto.ljust(ANCHO_CAJA)
    print(CIAN + "  ║" + RESET + color + relleno + RESET + CIAN + "║" + RESET)


def borde(izquierda, derecha):
    print(CIAN + "  " + izquierda + "═" * ANCHO_CAJA + derecha + RESET) # "algo" + "=========================" + "algo"


def imprimir_menu(juegos, mensaje=""): # se encarga ahora si de dibujar todo el menu
    limpiar_pantalla()
    print()
    borde("╔", "╗") # "╔════════════════════════════════════════════╗"
    linea_caja("P y A r c a d e".center(ANCHO_CAJA), NEGRITA + CIAN) # Titulo
    linea_caja("Consola de juegos clásicos".center(ANCHO_CAJA), AMARILLO) # Sub titulo
    borde("╠", "╣") # "╠════════════════════════════════════════════╣"
    linea_caja() # "║                                            ║" como un enter

    for i, (nombre, funcion, dificultad) in enumerate(juegos, start=1): # es meramente un desempaquetado en cada ciclo
        if funcion is None:
            # Juego todavía no disponible: se muestra en gris
            texto = f"   [{i}]  {nombre.ljust(24)} (pronto)"
            linea_caja(texto, GRIS)
        else:
            texto = f"   [{i}]  {nombre.ljust(24)} {estrellas(dificultad)}"
            linea_caja(texto, NEGRITA)

    linea_caja()
    linea_caja("   [0]  Salir", GRIS)
    linea_caja()
    borde("╚", "╝")
    print()

    if mensaje:
        print("  " + mensaje)
    else:
        print()


def pedir_opcion(juegos, mensaje=""): #se usa para validar que el usiario no se equivoque al digitar la opcion
    while True:
        imprimir_menu(juegos, mensaje)
        entrada = input(AMARILLO + "  ➤ Elige un juego: " + RESET)
        try:
            opcion = int(entrada)
            if 0 <= opcion <= len(juegos): #valida que el numero este en el rango permitido
                return opcion
            mensaje = ROJO + f"Elige un número entre 0 y {len(juegos)}." + RESET
        except ValueError: # por si escribe algo diferente a un numero
            mensaje = ROJO + "Entrada inválida. Escribe solo el número." + RESET


def menu(juegos): # el menu del juego 
    mensaje = ""
    while True:
        opcion = pedir_opcion(juegos, mensaje) # pedimos el juego y a su vez imprimimos las opciones
        mensaje = ""

        if opcion == 0: # si escoge la ocion 0 es como apagar la consola
            animacion_despedida()
            break

        nombre, funcion, dificultad = juegos[opcion - 1] # desempaquetamos la infromacion del juego escodigo
        if funcion is None:
            mensaje = GRIS + f"'{nombre}' todavía no está disponible. ¡Pronto!" + RESET
        else:
            funcion()  # Ejecutamos el juego


def main():
    os.system("")  # activa los colores ANSI en Windows
    animacion_inicio()
    menu(JUEGOS)


if __name__ == "__main__":
    main()