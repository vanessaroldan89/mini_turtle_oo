class Tortuga:
    def __init__(self) -> None:
        # Estado interno de cada tortuga
        self.posicion_x = 0

    def adelante(self, pasos: int) -> None:
        """
        Mueve la tortuga hacia la derecha y dibuja un tramo horizontal.
        """
        if pasos <= 0:
            return

        linea = " " * self.posicion_x + "_" * pasos
        print(linea)

        # Actualizar la posición de ESTA tortuga
        self.posicion_x += pasos

    def abajo(self, pasos: int) -> None:
        """
        Dibuja un poste vertical en la columna actual de ESTA tortuga.
        """
        if pasos <= 0:
            return

        for _ in range(pasos):
            linea = " " * self.posicion_x + "|"
            print(linea)

    def reiniciar(self) -> None:
        """
        Reinicia la posición horizontal de ESTA tortuga.
        """
        self.posicion_x = 0
