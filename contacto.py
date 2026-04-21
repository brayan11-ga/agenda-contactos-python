# Este módulo define la clase Contacto, que representa a un contacto individual de la agenda
class Contacto:
    # Constructor: se ejecuta al crear un nuevo contacto, recibe nombre y teléfono
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono
    
    # Devuelve los datos del contacto
    def  info_contacto(self):
        return f"Nombre: {self.nombre} Telefono: {self.telefono}"

    # Agregamos esto para que el DICCIONARIO sepa cómo mostrarse
    def __repr__(self):
        return f"{self.telefono}"