class Pieza:
    
    def __init__(self, codigo, descripcion, costo, lote, cantidad, reposiciones):
        self.codigo = codigo
        self.descripcion = descripcion
        self.costo = costo
        self.lote = lote
        self.cantidad = cantidad
        self.reposiciones = reposiciones

    def __str__(self):
        return f" Su código es: {self.codigo}\n Su descripción es: {self.descripcion}\n Su costo es de: {self.costo} USD\n El tamaño de lote de reposicion es: {self.lote}\n Cantidad disponible: {self.cantidad}"