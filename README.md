# Salir del laberinto

*[Read in English](README.en.md)*

Un robot está en algún lugar dentro de un laberinto. Escribe un programa que lo saque de *cualquier* laberinto.

## Laberintos

Los laberintos son archivos de texto. ⬛ es una pared, ⬜ es una casilla libre y 🤖 es el robot.
(Si no puedes escribir emojis, también valen `#` para la pared, `.` para la casilla libre y `R` para el robot.)
El robot escapa cuando llega a una casilla libre del borde del laberinto.

```
⬛⬛⬛⬛⬛⬛⬛
⬛⬜⬜⬜⬛⬜⬛
⬛⬜⬛⬜⬛⬜⬛
⬛⬜⬛🤖⬛⬜⬛
⬛⬜⬛⬛⬛⬜⬛
⬛⬜⬜⬜⬜⬜⬛
⬛⬛⬛⬜⬛⬛⬛
```

## Tu código

Tu archivo debe definir una función, `escape(robot)`. El robot solo puede detectar las casillas que tiene al lado:

| Instrucción | Qué hace |
|---|---|
| `robot.front_is_clear()` | `True` si no hay pared delante |
| `robot.left_is_clear()` | `True` si no hay pared a la izquierda |
| `robot.right_is_clear()` | `True` si no hay pared a la derecha |
| `robot.move()` | Avanza una casilla (¡se choca si hay una pared!) |
| `robot.turn_left()` / `robot.turn_right()` | Gira 90° sin moverse |
| `robot.escaped()` | `True` cuando el robot ha llegado a la salida |
| `robot.position()` | `(fila, columna)`, útil para recordar por dónde has pasado |
| `robot.facing()` | `"N"`, `"E"`, `"S"` u `"W"` (norte, este, sur, oeste) |

El robot empieza mirando al norte (hacia arriba). Su batería dura 1000 movimientos.

Mira `C0.py` para ver un ejemplo (un algoritmo malo: ¿puedes hacerlo mejor?).

## Pruebas

```
python3 maze.py C0.py M0.txt
```

Se dibuja el camino del robot (🟨) sobre el laberinto y después el resultado, por ejemplo:

```
C3.py on M4.txt: ✅ escaped in 11 steps
```

(`escaped in 11 steps` = escapó en 11 pasos; `battery empty` = se quedó sin batería; `crashed into a wall` = se chocó contra una pared.)
