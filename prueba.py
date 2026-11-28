import random
import requests
import urllib.request
import json


def limpiar_palabra(texto):
    # Quita tildes sin dañar la "ñ"
    tildes = str.maketrans("áéíóúü", "aeiouu")
    return texto.lower().translate(tildes)

# url de la api que contiene todas las palabras
URL_API = "https://random-word-api.herokuapp.com/word"


def obtener_palabra_api(min_letras=5, dificultad=3, max_intentos=10):
    #queremos una palabra de minimo 5 letras que no sea tan comun y en español
    parametros = {"number": 5, "lang": "es", "diff": dificultad}

    for _ in range(max_intentos): #solucitaremos palabras hasta que una nos sirva
        try:
            respuesta = requests.get(URL_API, params=parametros, timeout=10) #timeout=10 si no responde en 10 segundo manda error para que no se quede congelado para simepre
            respuesta.raise_for_status()
            palabras = respuesta.json()
        except (requests.RequestException, ValueError):
            continue  # Error de red o respuesta inválida: se intenta otra vez

        for palabra in palabras:
            if " " not in palabra and len(palabra) >= min_letras:
                return palabra

    return None

CATEGORIAS = {
    "Alimentos": [
        "manzana", "fresa", "sandia", "melon", "frambuesa", "durazno",
        "cereza", "aguacate", "mandarina", "granadilla", "tomate", "arandano",
        "naranja", "banano", "papaya", "guayaba", "maracuya", "guanabana",
        "lulo", "mora", "ciruela", "mango", "pera", "limon",
        "coco", "zanahoria", "brocoli", "espinaca", "lechuga", "cebolla",
        "pepino", "pimenton", "lenteja", "garbanzo", "almendra", "avellana"
    ],
    "Tecnologia": [
        "programacion", "desarrollo", "procesador", "teclado", "monitor", "internet",
        "algoritmo", "variable", "funcion", "condicional", "bucle", "servidor",
        "navegador", "software", "hardware", "memoria", "pantalla", "bateria",
        "cargador", "archivo", "carpeta", "sistema", "codigo", "consola",
        "terminal", "camara", "microfono", "altavoz", "conexion", "antena",
        "satelite", "robotica", "aplicacion", "interfaz", "compilador", "diccionario"
    ],
    "Objetos": [
        "computador", "celular", "televisor", "congelador", "corrector", "espatula",
        "estufa", "audifonos", "impresora", "ventilador", "resaltador", "esfero",
        "cuaderno", "mochila", "maleta", "billetera", "paraguas", "sombrilla",
        "espejo", "cepillo", "almohada", "cobija", "lampara", "escritorio",
        "armario", "candado", "linterna", "tijeras", "grapadora", "calculadora",
        "reloj", "gafas", "botella", "sarten", "licuadora", "microondas"
    ]
}

print(random.choice(CATEGORIAS["Alimentos"]))
print(list(CATEGORIAS)[0])
print(list(CATEGORIAS.keys())[0])