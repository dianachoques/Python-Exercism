"""Lectura de filas y columnas de una matriz de enteros"""

class Matrix:
    """Matriz de enteros construida a partir de un texto
    """
    def __init__(self, matrix_string):
        """Convierte el texto a una lista de filas de enteros
        Args:
            matrix_string (str): Filas separadas por saltos de linea y valores separados por espacios
        """
        self._filas = [
            [int(valor) for valor in linea.split()]
            for linea in matrix_string.splitlines()
        ]

    def row(self, index):
        """Devuelve una fila de la matriz
        Args:
            index (int): Número de fila, empezando en 1.
        Returns:
            list[int]: Lista de la fila requerida
        """
        return list(self._filas[index - 1])

    def column(self, index):
        """Devuelve una columna de la matriz
        Args:
            index (int): Número de columna, empezando en 1.
        Returns:
            list[int]: Lista de la columna requerida
        """
        return [fila[index - 1] for fila in self._filas]