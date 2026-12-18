from abc import ABC, abstractmethod
class Cliente(ABC):
    def __init__(self, id, telefono, correo):
        self.id = id
        self.telefono = telefono
        self.correo = correo

    @abstractmethod
    def descuento(self):
        pass

    @abstractmethod
    def __str__(self):
        pass

class ClienteParticular (Cliente):
    def __init__(self,id, telefono, correo, cedula, nombre):
        super().__init__(id, telefono, correo) 
        self.__cedula = cedula
        self.nombre = nombre

    @property
    def cedula(self):
        return self.__cedula
    
    def descuento(self,precio):
        return precio

    def __str__(self):
        return f"Cédula: {self.cedula}\n Nombre: {self.nombre}\n ID: {self.id}\n Teléfono: {self.telefono}\n Correo: {self.correo}" 
    

class Empresa (Cliente):
    def __init__(self,id, telefono, correo, rut, nombre, web):
        super().__init__(id, telefono, correo) 
        self.__rut = rut
        self.nombre = nombre
        self.web = web

    @property
    def rut(self):
        return self.__rut

    def descuento(self, precio):
        return precio*0.8

    def __str__(self):
        return f"ID: {self.id}\n Teléfono: {self.telefono}\n  Correo: {self.correo}\n Rut: {self.rut} Nombre: {self.nombre}\n Web: {self.web}" 