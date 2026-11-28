import time

# Reutilizamos lo que ya hicimos en la animación de inicio
from Animaciones.inicio import (
    FOTOGRAMAS_ENCENDIDO, mostrar_fotograma, limpiar_pantalla,
    NEGRITA, CIAN, AMARILLO, GRIS,
)


def escena_mensaje():
    mensaje = "¡Gracias por jugar PyArcade!"
    for i in range(len(mensaje) + 1):
        mostrar_fotograma(["", "", mensaje[:i].ljust(len(mensaje))],
                          NEGRITA + AMARILLO, 0.04)
    time.sleep(0.8)


def escena_apagado():
    for fotograma in reversed(FOTOGRAMAS_ENCENDIDO):
        mostrar_fotograma(["", "", fotograma], GRIS, 0.1)

    # El punto final parpadea y se apaga
    for i in range(4):
        if i % 2 == 0:
            mostrar_fotograma(["", "", "."], NEGRITA + CIAN, 0.15)
        else:
            mostrar_fotograma(["", "", ""], GRIS, 0.15)
    limpiar_pantalla()


def animacion_despedida():
    print("\033[?25l", end="")  # oculta el cursor
    try:
        escena_mensaje()
        escena_apagado()
    finally:
        print("\033[?25h", end="")  # vuelve a mostrar el cursor


if __name__ == "__main__":
    animacion_despedida()