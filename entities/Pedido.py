from datetime import datetime

class Pedido:
    def __init__(self,cliente,maquina,fecha_recibido,fecha_entregado,estado):
        self.cliente = cliente
        self.maquina = maquina
        self.fecha_recibido = fecha_recibido
        self.fecha_entregado = fecha_entregado
        self.estado = estado

    def precio(self, costo):
        precio = costo*(3/2)
        return self.cliente.descuento(precio)
    
    def actualizar_stock(self):
        for req in self.maquina.requerimientos:
            if req.pieza.cantidad < req.cantidad:
                print(f"No hay suficiente stock de la pieza {req.pieza.descripcion}")
                return  # No descuenta nada
        for req in self.maquina.requerimientos:
            req.pieza.cantidad -= req.cantidad

    def entregar(self):
        self.estado = "entregado"
        self.fecha_entregado = datetime.now().replace(microsecond=0)