# Este módulo maneja la persistencia: guardar y cargar contactos desde un archivo .txt
from contacto import Contacto 

# Recibe la lista de contactos y escribe cada uno en el archivo "contactos.txt"
# Cada contacto se guarda en una línea usando el formato de info_contacto()
def exportar_contactos(lista_contactos):
    with open("contactos.txt", "w") as archivo:
        for objeto in lista_contactos:
            archivo.write(objeto.info_contacto() + "\n")

# Lee el archivo "contactos.txt" y agrega cada contacto guardado a la agenda
# Así al iniciar el programa, se recuperan los contactos de la sesión anterior
def cargar_contactos(agenda):
    try:
        with open("contactos.txt", "r") as archivo:
            for linea in archivo:
                # Eliminamos espacios y saltos de línea al inicio y final
                linea = linea.strip()
                if linea:
                    # Separamos la línea en nombre y teléfono usando " Telefono: " como delimitador
                    partes = linea.split(" Telefono: ")
                    nombre = partes[0].replace("nombre: ", "").strip()
                    telefono = partes[1].strip()

                    # Usamos el método de la agenda para agregar el contacto recuperado
                    agenda.agregar_contacto(nombre, telefono)
    # Si el archivo no existe (primera vez que se ejecuta), simplemente no hace nada
    except FileNotFoundError:
        pass