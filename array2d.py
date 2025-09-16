class Arreglo2D:
    def __init__(self, filas, columnas):
        self._filas = filas
        self._columnas = columnas
        self._grilla = [[0 for _ in range(columnas)] for _ in range(filas)]

    def obtener_num_filas(self):
        return self._filas

    def obtener_num_columnas(self):
        return self._columnas

    def limpiar(self, valor):
        for f in range(self._filas):
            for c in range(self._columnas):
                self._grilla[f][c] = valor

    def __getitem__(self, indice):
        fila, col = indice
        return self._grilla[fila][col]

    def __setitem__(self, indice, valor):
        fila, col = indice
        self._grilla[fila][col] = valor

    def __str__(self):
        resultado = ""
        for f in range(self._filas):
            for c in range(self._columnas):
                resultado += "█ " if self._grilla[f][c] == 1 else ". "
            resultado += "\n"
        return resultado
