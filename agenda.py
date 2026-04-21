# Importamos la clase Contacto desde el módulo contacto.py y le ponemos el alias "Ct" para escribir menos
from contacto import Contacto as Ct

# Esta clase maneja toda la lógica de la agenda: agregar, buscar, editar y eliminar contactos
class Agenda:
    # Constructor: inicializa un diccionario vacío donde se guardarán los contactos
    # La clave del diccionario es el nombre y el valor es el objeto Contacto
    def __init__(self):
        self.diccionario_contactos = {}

    # Agregar contacto
    # Crea un objeto Contacto y lo guarda en el diccionario usando el nombre como clave
    def agregar_contacto(self, nombre, telefono):
        nuevo_contacto = Ct(nombre, telefono)
        self.diccionario_contactos[nombre] = nuevo_contacto

    # Obtener todos los contactos
    # Devuelve una lista con todos los objetos Contacto almacenados en el diccionario
    def obtener_todos_los_contactos(self):
        return list(self.diccionario_contactos.values())

    # Buscar contacto
    # Busca un contacto por nombre; si no existe, retorna None en vez de dar error
    def buscar_contacto(self, nombre):
        return self.diccionario_contactos.get(nombre)

    # Editar contacto
    # Si el contacto existe, actualiza su teléfono y retorna True; si no existe, retorna False
    def editar_contacto(self, nombre, nuevo_telefono):
        if nombre in self.diccionario_contactos:
            self.diccionario_contactos[nombre].telefono = nuevo_telefono
            return True
        return False

    # Eliminar contacto
    # Si el contacto existe, lo borra del diccionario y retorna True; si no existe, retorna False
    def eliminar_contacto(self, nombre):
        if nombre in self.diccionario_contactos:
            del self.diccionario_contactos[nombre]
            return True
        return False

    