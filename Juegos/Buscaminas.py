import random

filas=13
columnas=6
numeroMinas=10

def creacion_tablero():
    tablero=[]
    for i in range(filas):
        fila=[]
        for j in range(columnas):
            fila.append('-')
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

                     
def jugarBuscaMinas():
    tablero=creacion_tablero()
    minas(tablero)
    pos_minas(tablero)
    mostrar_tablero(tablero)

if __name__ == "__main__":
    jugarBuscaMinas()
