<div align="center">

```
██████╗ ██╗   ██╗ █████╗ ██████╗  ██████╗ █████╗ ██████╗ ███████╗
██╔══██╗╚██╗ ██╔╝██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝
██████╔╝ ╚████╔╝ ███████║██████╔╝██║     ███████║██║  ██║█████╗  
██╔═══╝   ╚██╔╝  ██╔══██║██╔══██╗██║     ██╔══██║██║  ██║██╔══╝  
██║        ██║   ██║  ██║██║  ██║╚██████╗██║  ██║██████╔╝███████╗
╚═╝        ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═════╝ ╚══════╝
```

### Consola de juegos clásicos para la terminal, hecha en Python

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Terminal](https://img.shields.io/badge/Interfaz-Terminal-2F2F2F?style=for-the-badge&logo=windowsterminal&logoColor=white)
![Juegos](https://img.shields.io/badge/Juegos-5-8A2BE2?style=for-the-badge)
![Dependencias](https://img.shields.io/badge/Dependencias-ninguna-2EA44F?style=for-the-badge)

[Características](#-características) •
[Juegos](#-juegos) •
[Instalación](#-instalación) •
[Cómo jugar](#-cómo-jugar) •
[Estructura](#-estructura-del-proyecto) •
[Autores](#-autores)

</div>

---

## 📖 Sobre el proyecto

**PyArcade** imita una consola de videojuegos, pero dentro de la terminal: se enciende con una animación, muestra un menú con los juegos disponibles y se apaga con una animación de despedida.

Es el proyecto final del curso **Introducción a Ciencias de la Computación**. Su objetivo es reunir en una sola aplicación lo aprendido en el semestre: condicionales, ciclos, funciones, listas, diccionarios, matrices, recursividad y manejo de errores. Todo lo visual (logos, tableros y animaciones) está dibujado con caracteres de texto y colores ANSI, sin interfaz gráfica ni librerías externas.

## ✨ Características

- 🎬 **Animación de encendido** fotograma por fotograma: la pantalla se enciende, el logo aparece columna por columna, hay un destello de colores y una barra de carga.
- 🕹️ **Menú central** dibujado en un recuadro, con la dificultad de cada juego en estrellas. Al terminar cualquier juego, el programa vuelve al menú.
- 🛡️ **Validación de entradas**: el menú no se cae si el usuario escribe letras o números fuera de rango, y muestra el error en rojo.
- 🎨 **Colores ANSI** en toda la interfaz, compatibles con Windows, macOS y Linux.
- 🌙 **Animación de despedida**: el encendido al revés, como una consola que se apaga.
- 📦 **Sin dependencias**: solo usa la biblioteca estándar de Python.

## 🎮 Juegos

| # | Juego | Dificultad | Qué lo hace especial |
|:-:|---|:-:|---|
| 1 | **Adivina el número** | ★☆☆ | Tu número aparece en dígitos gigantes, con una flecha animada que te dice si el secreto es mayor o menor. |
| 2 | **Piedra, papel o tijera** | ★☆☆ | Modo contra la máquina o contra otra persona, con elecciones ocultas y una cuenta regresiva animada. |
| 3 | **Ahorcado** | ★★☆ | Tres categorías con 36 palabras cada una y un dibujo que avanza con cada error. |
| 4 | **Triki** | ★★☆ | Dos jugadores, y cada casilla se elige con el teclado numérico, como en una cuadrícula real. |
| 5 | **Buscaminas** | ★★★ | Tablero de 13 × 6 con 10 minas y banderas. Al abrir una zona vacía, se destapa sola de forma recursiva. |

## 🚀 Instalación

### Requisitos

- **Python 3.8** o superior ([descargar](https://www.python.org/downloads/))
- Una terminal con soporte de colores. En Windows se recomienda **Windows Terminal** o la terminal integrada de **VS Code**.

### Pasos

```bash
# 1. Clona el repositorio
git clone https://github.com/felixBD04/pyarcade-consola.git

# 2. Entra a la carpeta del proyecto
cd pyarcade-consola

# 3. ¡Enciende la consola!
python main.py
```

> [!IMPORTANT]
> Ejecuta siempre `python main.py` **desde la carpeta raíz** del proyecto. Así Python encuentra las carpetas `Animaciones` y `Juegos`.

> [!TIP]
> En macOS y Linux puede que tengas que usar `python3 main.py`.

## 🕹️ Cómo jugar

Al encender la consola, presiona **Enter** después de la animación. En el menú, escribe el número del juego y presiona **Enter**. La opción `0` apaga la consola.

```
  ╔════════════════════════════════════════════╗
  ║              P y A r c a d e               ║
  ║         Consola de juegos clásicos         ║
  ╠════════════════════════════════════════════╣
  ║                                            ║
  ║   [1]  Adivina el número        ★☆☆        ║
  ║   [2]  Piedra, papel o tijera   ★☆☆        ║
  ║   [3]  Ahorcado                 ★★☆        ║
  ║   [4]  Triki                    ★★☆        ║
  ║   [5]  Buscaminas               ★★★        ║
  ║                                            ║
  ║   [0]  Salir                               ║
  ║                                            ║
  ╚════════════════════════════════════════════╝

  ➤ Elige un juego:
```

<details>
<summary><b>🔢 Adivina el número</b></summary>

<br>

La consola piensa un número entre **1 y 100**. Escribe tu intento y mira la flecha:

- ▲ **Amarilla hacia arriba**: el número secreto es **mayor**.
- ▼ **Roja hacia abajo**: el número secreto es **menor**.
- ✓ **Chulo verde**: ¡lo adivinaste!

Debajo se muestra el rango donde puede estar el número, que se va cerrando con cada intento.

</details>

<details>
<summary><b>✊ Piedra, papel o tijera</b></summary>

<br>

Elige un modo:

| Tecla | Modo |
|:-:|---|
| `1` | Contra la máquina |
| `2` | Contra otro jugador (lo que escribe cada uno queda oculto) |
| `3` | Volver al menú |

Luego elige `1` Piedra, `2` Papel o `3` Tijera. La piedra le gana a la tijera, la tijera al papel y el papel a la piedra.

</details>

<details>
<summary><b>🪢 Ahorcado</b></summary>

<br>

1. Elige una categoría: **Alimentos**, **Tecnología** u **Objetos**.
2. Escribe una letra por turno.
3. Si la letra está en la palabra, aparece en su lugar. Si no, el dibujo avanza.
4. Ganas si completas la palabra antes de **8 errores**.

</details>

<details>
<summary><b>❌ Triki</b></summary>

<br>

Partida para dos jugadores: el **Jugador 1** usa `O` y el **Jugador 2** usa `X`. Cada casilla corresponde a una tecla del teclado numérico:

```
 7 │ 8 │ 9
───┼───┼───
 4 │ 5 │ 6
───┼───┼───
 1 │ 2 │ 3
```

Gana quien complete primero una fila, una columna o una diagonal.

</details>

<details>
<summary><b>💣 Buscaminas</b></summary>

<br>

El tablero tiene **13 filas × 6 columnas** y **10 minas** escondidas. En cada turno:

1. Elige una acción: `1` Excavar o `2` Poner o quitar una bandera.
2. Escribe la **fila** (0 a 12) y la **columna** (0 a 5).

Cada número indica cuántas minas hay alrededor de esa casilla. Ganas al destapar todas las casillas que no tienen minas.

</details>

## 📁 Estructura del proyecto

```
pyarcade-consola/
├── main.py                  # Punto de entrada: menú principal y ciclo del programa
├── Animaciones/
│   ├── inicio.py            # Animación de encendido
│   └── despedida.py         # Animación de apagado
└── Juegos/
    ├── adivinar.py          # Adivina el número
    ├── piedraPapelTijera.py # Piedra, papel o tijera
    ├── Ahorcado.py          # Ahorcado
    ├── triki.py             # Triki
    └── Buscaminas.py        # Buscaminas
```

Cada juego también se puede ejecutar solo, para probarlo sin pasar por el menú:

```bash
python -m Juegos.triki
```

## 🧩 Cómo agregar un juego nuevo

El menú se construye a partir de una lista, así que agregar un juego son solo dos pasos en `main.py`:

**1.** Importa la función que inicia el juego:

```python
from Juegos.mi_juego import jugarMiJuego
```

**2.** Agrégalo a la lista `JUEGOS` con su nombre, su función y su dificultad (de 1 a 3):

```python
JUEGOS = [
    ...
    ("Mi juego", jugarMiJuego, 2),
]
```

El menú lo muestra automáticamente con sus estrellas. Si la función es `None`, el juego aparece en gris como *(pronto)*.

## 🗺️ Próximas mejoras

- [ ] Validar todas las entradas numéricas en Ahorcado y Buscaminas
- [ ] Marcador de puntajes de la sesión
- [ ] Modo contra la computadora en Triki
- [ ] 🐍 Snake
- [ ] 🧱 Tetris

## 👥 Autores

<table>
  <tr>
    <td align="center">
      <b>Juan</b><br>
      <a href="https://github.com/felixBD04">@felixBD04</a><br>
      <sub>Menú · Adivina · Piedra... · Triki</sub>
    </td>
    <td align="center">
      <b>Alison</b><br>
      <sub>Ahorcado · Buscaminas</sub>
    </td>
  </tr>
</table>

---

<div align="center">

Proyecto final de **Introducción a Ciencias de la Computación** · 2026

<sub>Hecho con 🐍 y mucha consola</sub>

</div>
