from mini_turtle_oo import Tortuga

print("Tortuga 1 (t1):\n")
t1 = Tortuga()
t1.adelante(3)
t1.abajo(2)

print("\nTortuga 2 (t2):\n")
t2 = Tortuga()
t2.adelante(5)
t2.abajo(1)

print("\nMás movimientos de t1 (no afecta a t2):\n")
t1.adelante(2)
t1.abajo(1)

print("\nReiniciamos t2 (t1 no se toca):\n")
t2.reiniciar()
t2.adelante(4)