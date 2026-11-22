import random

alimentos = ["manzana", "fresa", "sandia", "melon", "frambuesa", "durazno", "cereza", "aguacate",
             "mandarina", "granadilla", "tomate", "arandano"]
tecnologia = ["programacion","desarrollo", "procesador", "teclado", "monitor",
             "internet", "algoritmo", "variable", "funcion", "condicional", "bucle", ]
objetos = ["computador", "celular", "televisor", "congelador","corrector", "espatula", "estufa",
           "audifonos","impresora","ventilador", "resaltador","esfero"]

RESET = "\033[0m"
NEGRITA = "\033[1m"
CIAN = "\033[96m"
VERDE = "\033[92m"
ROJO = "\033[91m"
CAFE = "\033[38;5;94m"

#Creación del dibujo del ahorcado dependiendo el número de errores que se lleven
def incorrecto(numero_errores:int):
    if numero_errores == 1:
        print(CAFE+"\n__________"\
            "\n|\n|\n|\n|\n|\n" \
            "------------"+RESET)
    elif numero_errores ==2:
        print(f"{CAFE}\n__________" \
            f"\n|{RESET}    |{CAFE}\n|\n|\n|\n|\n" \
            f"------------{RESET}")
    elif numero_errores ==3:
        print(f"{CAFE}\n__________" \
            f"\n|{RESET}     |\n{CAFE}|    🙂\n|\n|\n|\n"        
            f"------------{RESET}")
    elif numero_errores == 4:
        print(f"{CAFE}\n__________" \
            f"\n|{RESET}     |\n{CAFE}|    🙂\n|{RESET}     |\n{CAFE}|\n|\n"        
            f"------------{RESET}")
    elif numero_errores == 5:
        print(f"{CAFE}\n__________" \
            f"\n|{RESET}     |\n{CAFE}|    🙂\n|{RESET}    /|{CAFE}\n|\n|\n"        
            f"------------{RESET}") 
    elif numero_errores==6:
        print(f"{CAFE}\n__________" \
            f"\n|{RESET}     |\n{CAFE}|    😰\n|{RESET}    /|\\{CAFE} \n|\n|\n"        
            f"------------{RESET}")   
    elif numero_errores==7:
        print(f"{CAFE}\n__________" \
            f"\n|{RESET}     |\n{CAFE}|    😰\n|{RESET}    /|\\{CAFE}\n|{RESET}    /{CAFE}\n|\n"        
            f"------------{RESET}")     
    elif numero_errores==8:             
        print(f"{CAFE}\n__________" \
            f"\n|{RESET}     |\n{CAFE}|    💀\n|{RESET}    /|\\{CAFE}\n|{RESET}    / \\{CAFE}\n|\n"        
            f"------------{RESET}")  

#Menú inicial del juego donde se elige la categoría de la palabra que se adivinara
def menu_Ahorcado():
    print(NEGRITA+CIAN+"Bienvenido/a al juego del ahorcado"+RESET)
    print("Seleccione una categoría:")
    print("   1. Alimentos")
    print("   2. Tecnología")
    print("   3. Objetos")

    categoria=int(input("Ingrese el número de la categoría que desea elegir: "))

    if categoria == 1:
        palabra_Adivinable = random.choice(alimentos) 
    elif categoria == 2:
        palabra_Adivinable = random.choice(tecnologia)
    elif categoria == 3:
        palabra_Adivinable = random.choice(objetos)
    else:
        print(f"{ROJO}No selecciono una opción válida, vuelva a ingresar: {RESET}")
        while categoria != 1 and categoria !=2 and categoria !=3:
            categoria=int(input("Ingrese el número de la categoría que desea elegir: "))

    return palabra_Adivinable

#Desarrollo del juego
def juego_Ahorcado():
    palabra_Adivinable=menu_Ahorcado()        
    palabra=["_"]*len(palabra_Adivinable)
    print(" ".join(palabra))
    errores=0
    #Definición del ciclo while para que se desarrolle mientras que hayan espacios en la palabra y los errores sean menos de 8        
    while "_" in palabra and errores <8:
        letra=(str(input("\nIngrese una letra: ")))
        letra=letra.lower()
        i=0
        #Recorrido de la palabra que se debe adivinar
        for j in palabra_Adivinable:
            #Si la letra ingresada esta en la palabra el "_" de la lista "palabra[]" es reemplazado por la letra correcta
            if j==letra:
                palabra[i]=j
            i+=1
        #Muestra la lista en una sola cadena
        print(" ".join(palabra))
        #Si la letra ingresada no hace parte de la palabra llama a la función "incorrecto()" para que dibuje el ahorcado
        if letra not in palabra_Adivinable:
            errores+=1
            incorrecto(errores)
            print(f"{ROJO}La letra '{letra}' no se encuentra en la palabra{RESET}")
        else:
            print(f"{VERDE}La '{letra}' sí está en la palabra{RESET}")

    if errores <8:
        print("")
        print(f"{NEGRITA}{VERDE}Felicidades Ganaste 😁{RESET}")
    else:
        print("")
        print(f"{NEGRITA}Has perdido 🙁{RESET}")
        print(f"La palabra final era: {palabra_Adivinable} ")

if __name__ == "__main__":
    juego_Ahorcado()