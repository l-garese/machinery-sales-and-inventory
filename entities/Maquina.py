class Maquina:
    def __init__(self, codigo, descripcion, requerimientos):
        self.codigo = codigo
        self.descripcion = descripcion
        self.requerimientos = requerimientos

    def costo_produccion(self):
        costo = 0
        for i in self.requerimientos:
            costo += i.pieza.costo*i.cantidad
        return costo

    def disponibilidad(self):
        for i in self.requerimientos:
            if i.cantidad <= i.pieza.cantidad:
                return True
            else:
                return False

    def agregar_requerimiento(self, req):
        self.requerimientos.append(req)

    def __str__(self):
        return f"Código: {self.codigo}\n Descripcion: {self.descripcion}"