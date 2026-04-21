# Punto de entrada del programa - Aquí se ejecuta toda la Agenda Telefónica
# Importamos la clase Agenda y las funciones de manejo de archivos desde sus módulos
from agenda import Agenda
from archivo import exportar_contactos, cargar_contactos

# Creamos el objeto agenda que almacenará todos los contactos en memoria
agenda = Agenda()

# Al iniciar, cargamos los contactos que estén guardados en el archivo .txt
cargar_contactos(agenda)

# Bucle principal: mantiene el programa corriendo hasta que el usuario elija salir
while True:
    print("\n--- Menú de opciones ---")
    print("1. Agregar contacto")
    print("2. Ver Contactos")
    print("3. Buscar un Contacto")
    print("4. Editar Contacto")
    print("5. Eliminar Contacto")
    print("6. Exportar Contactos")
    print("7. Salir")
    
    opcion = int(input("\nSeleccione una opción: "))
    
    # Opción 1: Pide nombre y teléfono al usuario y los agrega a la agenda
    if opcion == 1:
        print("\n ---- Agregar Contacto ----")
        nombre = input("Nombre: ").lower()
        telefono = input("Telefono: ")
        agenda.agregar_contacto(nombre, telefono)
        print(f"Contacto {nombre} agregado correctamente")
        
    # Opción 2: Muestra todos los contactos guardados en la agenda
    elif opcion == 2:
        contactos = agenda.obtener_todos_los_contactos()
        print("----- Lista de Contactos -----")
        if not contactos:
            print("No hay contactos\n")
        else:
            for contacto in contactos:
                print(contacto.info_contacto())
            
    # Opción 3: Busca un contacto por nombre y muestra su información
    elif opcion == 3:
        print("------ Buscar Contacto ------")
        nombre = input("Ingrese el nombre: ").lower()
        contacto = agenda.buscar_contacto(nombre)
        
        if contacto:
            print("Contacto encontrado:")
            print(contacto.info_contacto())
        else:
            print("El contacto no existe en la agenda.")
            
    # Opción 4: Permite cambiar el teléfono de un contacto existente
    elif opcion == 4:
        nombre = input("Nombre del contacto a editar: ").lower()
        nuevo_telefono = input("Nuevo teléfono: ")
        if agenda.editar_contacto(nombre, nuevo_telefono):
            print("Contacto actualizado correctamente.\n")
        else:
            print("No se pudo editar. El contacto no existe.\n")
                
    # Opción 5: Elimina un contacto de la agenda por nombre
    elif opcion == 5:
        nombre = input("Nombre del contacto a eliminar: ").lower()
        if agenda.eliminar_contacto(nombre):
            print("Contacto eliminado correctamente.\n")
        else:
            print("El contacto no existe.\n")

    # Opción 6: Guarda todos los contactos en el archivo contactos.txt
    elif opcion == 6:
        contactos = agenda.obtener_todos_los_contactos()
        exportar_contactos(contactos)
        print("Contactos exportados correctamente.\n")
                
    # Opción 7: Sale del bucle y termina el programa
    elif opcion == 7:
        print("El programa ha finalizado")
        break

    else:
        print("Opción inválida.\n")