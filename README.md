# 📖 Agenda Telefónica en Python (POO)

Este es un mini-proyecto de consola desarrollado en Python. El objetivo principal de este desarrollo es aplicar los conceptos fundamentales de la **Programación Orientada a Objetos (POO)**, la modularización del código y la persistencia básica de datos.

## 🚀 Características Principales

* **Arquitectura Modular:** El código está dividido lógicamente (Modelo, Lógica de Negocio y Persistencia) para facilitar su mantenimiento.
* **Manejo de Memoria Eficiente:** Uso de diccionarios en lugar de listas para búsquedas rápidas de contactos.
* **Persistencia de Datos:** Los contactos se guardan y cargan localmente usando un archivo de texto plano (`contactos.txt`), asegurando que la información no se pierda al cerrar el programa.
* **Manejo de Excepciones:** Prevención de cierres inesperados mediante el manejo de errores (ej. cuando el archivo de guardado aún no existe).

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 3.x
* **Paradigma:** Programación Orientada a Objetos (POO)
* **Almacenamiento:** Manejo nativo de archivos I/O (Lectura/Escritura de `.txt`)

## ⚙️ Estructura del Proyecto

* `main.py`: Archivo principal que ejecuta la interfaz de consola y el menú interactivo.
* `agenda.py`: Contiene la clase `Agenda`, encargada de toda la lógica (agregar, buscar, editar, eliminar).
* `contacto.py`: Define la clase `Contacto` (el modelo de datos).
* `archivo.py`: Módulo especializado en la lectura y escritura del archivo de texto.

## 💻 Cómo ejecutarlo

1. Clona este repositorio o descarga los archivos.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta el archivo principal con el comando:
   ```bash
   python main.py