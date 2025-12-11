# Mini Turtle OO 🐢

Versión orientada a objetos del proyecto Mini-Turtle.

## Clase principal

- Tortuga: encapsula el estado posicion_x y los métodos:
  - adelante(pasos)
  - abajo(pasos)
  - reiniciar()

## Ejemplo de uso

```python
from mini_turtle_oo import Tortuga

t1 = Tortuga()
t2 = Tortuga()

t1.adelante(3)
t2.adelante(5)

t1.reiniciar()
t2.abajo(2)