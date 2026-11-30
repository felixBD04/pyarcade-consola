import random

RESET = "\033[0m"
NEGRITA = "\033[1m"
CIAN = "\033[96m"
VERDE = "\033[92m"
ROJO = "\033[91m"
filas=13
columnas=6
numeroMinas=10
#chr(0x1F78F) = 🞏   chr(0x1F7AC) = 🞬    

def creacion_tablero(simbolo='-'):
    tablero=[]
    for i in range(filas):
        fila=[]
        for j in range(columnas):
            fila.append(simbolo)
        tablero.append(fila)
    return tablero

def minas(tablero):
    #lista de todas las parejas de coordenadas del tablero
    coordenadas =[(fil,col) for fil in range(filas) for col in range(columnas)]
    #Toma un conjunto de parejas de coordenadas, en este caso 10 que es el valor de 'numeroMinas'
    posMinas=random.sample(coordenadas, numeroMinas)
    #Recorre el tablero y en las posiciones elegidas en 'posMinas' aplica el '*' que corresponde a una mina
    for fil in range(filas):
        for col in range(columnas):
            if(fil,col) in posMinas:
                tablero[fil][col]='*'

def mostrar_tablero(tablero):
    #Imprime los indices de las columnas
    print("   "+" ".join(str(col) for col in range(columnas)))

    # Recorre las filas del tablero
    for fil in range(filas):
        fila=" ".join(str(f) for f in tablero[fil]) #Convierte cada fila del tablero en un string
        print(f"{fil:2} {fila}") #Imprime el indice de cada fila junto a la respectiva fila del tablero con fil:2 nos aseguramos de dejar un espacio para los números de 2 cifras

def pos_minas(tablero):
    #Muestra en el tablero el número que hay alrededor de cada mina
    for fil in range(filas):
        for col in range(columnas):
            if tablero[fil][col] =='-':
                contador = 0
                #Da el número que se encuentra alrededor de cada mina
                for dFil in range (-1,2): #Movimiento en filas (arriba, abajo)
                    for dCol in range (-1,2): #Movimiento en columnas (derecha, izquierda)
                            vecinoFil=fil+dFil
                            vecinoCol=col+dCol
                            if 0<=vecinoFil<filas and 0<=vecinoCol<columnas: #Revisa los extremos del tablero para que no se salga                          
                                if tablero[vecinoFil][vecinoCol]=='*':#Si encuentra una mina aumenta el contador
                                    contador+=1   
                if contador >0: 
                    tablero[fil][col]=contador #Reemplaza la posición fil,col por el número del contador de minas alrededor de esa posición
                else:
                    tablero[fil][col]='-'

def destapar_casillas(tableroO,tableroV,f,c): #Destapa las casillas que son indicadas por el usuario
    if 0<=f<filas and 0<=c<columnas and tableroV[f][c]==chr(0x1F78F):
        tableroV[f][c]=tableroO[f][c]
        casDestapadas=1
        if tableroO[f][c]=='-': #Si la casilla destapada tenia un '-' entonces destapa también las casillas de todos los vecinos
            for dFil in range (-1,2): #Movimiento en filas (arriba, abajo)
                for dCol in range (-1,2): #Movimiento en columnas (derecha, izquierda)
                        vecinoFil=f+dFil
                        vecinoCol=c+dCol
                        #Usa recursividad para destapar las casillas de los vecinos hasta que encuentre un caracter diferente a '-'
                        casDestapadas+= destapar_casillas(tableroO,tableroV,vecinoFil,vecinoCol) 
        return casDestapadas
    else: #No devuelve nada si la casilla ya esta destapada
        return 0
def jugarBuscaMinas():
    numeroBanderas=10
    tablero_Oculto=creacion_tablero()
    minas(tablero_Oculto)
    pos_minas(tablero_Oculto)
    tablero_Visible=creacion_tablero(chr(0x1F78F))
    print(NEGRITA+CIAN+"Bienvenido/a al juego del Buscaminas"+RESET)
    casillas_sinMinas=(filas*columnas)-numeroMinas
    cas_destapadas=0
    jugando=True
    while jugando==True and cas_destapadas<casillas_sinMinas:
        mostrar_tablero(tablero_Visible)
        print("Elija lo que quiere realizar: ")
        print("1. Excavar\t 2. Poner/Quitar bandera")
        opcion=int(input())
        while opcion!=1 and opcion!=2:
            print("No ingresó una opción válida, vuelva a ingresar")
            opcion=int(input())
        fila=(int(input("Ingrese la fila: ")))
        columna=(int(input("Ingrese la columna: ")))
        while fila>12 or fila<0 or columna<0 or columna>5:
            print("No ha ingresado un valor válido, intente de nuevo")
            fila=(int(input("Ingrese la fila: ")))
            columna=(int(input("Ingrese la columna: "))) 
        if opcion==1:   
            if tablero_Visible[fila][columna]==chr(0x1F7AC):
                print("Antes de excavar retire la bandera")        
            elif tablero_Oculto[fila][columna]=='*':
                print("")
                print(ROJO+NEGRITA+"Caíste en una mina, has perdido"+RESET)
                jugando=False
                mostrar_tablero(tablero_Oculto)
                print("")
                input("Presiona enter para continuar")

            elif tablero_Visible[fila][columna]==chr(0x1F78F): #Si la casilla no ha sido destapada entonces llama a la función destapar_casillas
                cas_destapadas+=destapar_casillas(tablero_Oculto,tablero_Visible, fila,columna)
            else:
                print("La casilla ya ha sido destapada")
        elif opcion==2:
            print("")
            if numeroBanderas==0:
                print("Ya ha puesto todas las banderas")
            #Pone la bandera
            elif tablero_Visible[fila][columna]==chr(0x1F78F):
                tablero_Visible[fila][columna]=chr(0x1F7AC)    
                numeroBanderas-=1
                print(f"Número de banderas: {numeroBanderas}")
            #Quita la bandera    
            elif tablero_Visible[fila][columna]==chr(0x1F7AC):
                tablero_Visible[fila][columna]=chr(0x1F78F)
                numeroBanderas+=1
                print(f"Número de banderas: {numeroBanderas}")
            else:
                print("Ese espacio ya ha sido descubierto")
    if cas_destapadas==casillas_sinMinas:
        print("")
        mostrar_tablero(tablero_Visible)
        print(VERDE+NEGRITA+"Felicidades, ganaste"+RESET)
        print("")
        input("Presiona enter para continuar")
        
if __name__ == "__main__":
    jugarBuscaMinas()
