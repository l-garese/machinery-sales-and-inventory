class Reposicion:
    def __init__(self, pieza, cantidad_lotes, fecha):
        self.pieza = pieza
        self.cantidad_lotes = cantidad_lotes
        self.fecha = fecha    

    def __str__(self):
        return f"Reposicion:\n pieza:{self.pieza}\n cantidad de lotes:{self.cantidad_lotes}"

    def costo(self, cant):
        costo = self.pieza.costo * cant
        return costo 

    def actualizar_stock(self):
        self.pieza.cantidad += self.cantidad_lotes*self.pieza.lote
        return self.pieza.cantidad