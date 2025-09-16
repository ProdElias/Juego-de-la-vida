from array2d import Arreglo2D

class JuegoDeLaVida:
    def __init__(self, filas, columnas):
        self._grilla = Arreglo2D(filas, columnas)
        self._filas = filas
        self._columnas = columnas

    def configurar(self, celulas_vivas):
        """
        celulas_vivas: lista de tuplas con coordenadas de células vivas iniciales
        """
        self._grilla.limpiar(0)
        for (f, c) in celulas_vivas:
            self._grilla[f, c] = 1

    def _contar_vecinos(self, fila, col):
        contador = 0
        for df in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if df == 0 and dc == 0:
                    continue
                f, c = fila + df, col + dc
                if 0 <= f < self._filas and 0 <= c < self._columnas:
                    contador += self._grilla[f, c]
        return contador

    def siguiente_generacion(self):
        nueva_grilla = Arreglo2D(self._filas, self._columnas)
        for f in range(self._filas):
            for c in range(self._columnas):
                vecinos = self._contar_vecinos(f, c)
                if self._grilla[f, c] == 1:
                    if vecinos == 2 or vecinos == 3:
                        nueva_grilla[f, c] = 1
                    else:
                        nueva_grilla[f, c] = 0
                else:
                    if vecinos == 3:
                        nueva_grilla[f, c] = 1
                    else:
                        nueva_grilla[f, c] = 0
        self._grilla = nueva_grilla

    def __str__(self):
        return str(self._grilla)
