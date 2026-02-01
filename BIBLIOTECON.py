import os
from datetime import datetime

class Cliente:
    def __init__(self, nombre, id_cliente):
        self.nombre = nombre
        self.id_cliente = id_cliente
        self.libros_alquilados = []
        self.historial = []

class Libro:
    def __init__(self, titulo, autor, genero, anio):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.anio = anio
        self.disponible = True

class Biblioteca:
    def __init__(self):
        self.libros = {}
        self.clientes = {}

    def agregar_libro(self, titulo, autor, genero, anio):
        self.libros[titulo] = Libro(titulo, autor, genero, anio)
        print(f"Libro '{titulo}' agregado correctamente.")
        input("Pulse ENTER para continuar")

    def quitar_libro(self, titulo):
        if titulo in self.libros:
            del self.libros[titulo]
            print("Libro eliminado correctamente.")
        else:
            print("Libro no encontrado.")
        input("Pulse ENTER para continuar")

    def prestar_libro(self, titulo, id_cliente):
        if titulo in self.libros and id_cliente in self.clientes:
            libro = self.libros[titulo]
            if libro.disponible:
                usuario = self.clientes[id_cliente]
                usuario.libros_alquilados.append(libro)
                libro.disponible = False
                usuario.historial.append((titulo, datetime.now().strftime("%d/%m/%Y %H:%M:%S")))
                print(f"'{titulo}' prestado correctamente al cliente con número de ID {usuario.id_cliente}.")
            else:
                print("El libro elegido no está disponible.")
        else:
            print("Libro o cliente no encontrados.")
        input("Pulse ENTER para continuar.")

    def devolver_libro(self, titulo, id_cliente):
        if id_cliente in self.clientes:
            cliente = self.clientes[id_cliente]
            for libro in cliente.libros_alquilados:
                if libro.titulo == titulo:
                    libro.disponible = True
                    cliente.libros_alquilados.remove(libro)
                    print(f"El libro '{titulo}' ha sido devuelto.")
                    break
            else:
                print("Libro no prestado.")
        else:
            print("Cliente no encontrado.")
        input("Pulse ENTER para continuar.")

    def registrar_cliente(self, nombre, id_cliente):
        if id_cliente not in self.clientes:
            self.clientes[id_cliente] = Cliente(nombre, id_cliente)
            print(f"Cliente '{nombre}' registrado correctamente.")
        input("Pulse ENTER para continuar")

    def buscar_libro(self, titulo):
        if titulo in self.libros:
            libro = self.libros[titulo]
            estado = "Disponible" if libro.disponible else "No disponible"
            print(f"Título: {libro.titulo} - Autor: {libro.autor} - Género: {libro.genero} - Año: {libro.anio} - Estado: {estado}")
        else:
            print("Libro no encontrado.")
        input("Pulse ENTER para continuar")
        

    def ver_libros_disponibles(self):
        disponibles = [libro for libro in self.libros.values() if libro.disponible]
        if disponibles:
            for libro in disponibles:
                print(f"Título: {libro.titulo} - Autor: {libro.autor} - Género: {libro.genero} - Año: {libro.anio}")
        else:
            print("No hay libros disponibles.")
        input("Pulse ENTER para continuar")

    def ver_historial_cliente(self, id_cliente):
        if id_cliente in self.clientes:
            cliente = self.clientes[id_cliente]
            if cliente.historial:
                print(f"Historial de préstamos de {cliente.nombre}:")
                for libro, fecha in cliente.historial:
                    print(f"- {libro} (Fecha: {fecha})")
            else:
                print("No hay historial de préstamos.")
        else:
            print("Cliente no encontrado.")
        input("Pulse ENTER para continuar")

    def ver_libros_prestados(self):
        prestados = [libro for libro in self.libros.values() if not libro.disponible]
        if prestados:
            for libro in prestados:
                print(f"Título: {libro.titulo} - Autor: {libro.autor} - Género: {libro.genero} - Año: {libro.anio}")
        else:
            print("No hay libros prestados.")
        input("Pulse ENTER para continuar")

def menu():
    biblioteca = Biblioteca()
    while True:
        print("BIBLIOTECA")
        print("1. CLIENTES")
        print("2. LIBROS")
        print("3. BUSCAR LIBRO")
        print("4. HISTORIAL DE CLIENTE")
        print("5. VER LIBROS PRESTADOS")
        print("0. Salir")
        opcion = int(input(""))
        os.system("cls")

        if opcion == 1:
            print("1. Registrar cliente")
            print("2. Ver clientes")
            subopcion = int(input(""))
            if subopcion == 1:
                nombre = input("Nombre del cliente: ")
                id_cliente = input("ID del cliente: ")
                biblioteca.registrar_cliente(nombre, id_cliente)
                os.system("cls")
            elif subopcion == 2:
                for cliente in biblioteca.clientes.values():
                    print(f"ID: {cliente.id_cliente} - Cliente: {cliente.nombre}")
                    
                input()
                os.system("cls")
            else:
                print("Opción no válida.")
            os.system("cls")

        elif opcion == 2:
            print("1. Agregar libro")
            print("2. Quitar libro")
            print("3. Ver libros disponibles")
            print("4. Prestar libro")  # Agregamos la opción para prestar libro
            subopcion = int(input(""))
            os.system("cls")
            if subopcion == 1:
                titulo = input("Título del libro: ")
                autor = input("Autor: ")
                genero = input("Género: ")
                anio = input("Año: ")
                biblioteca.agregar_libro(titulo, autor, genero, anio)
                os.system("cls")
            elif subopcion == 2:
                titulo = input("Título del libro a quitar: ")
                biblioteca.quitar_libro(titulo)
                os.system("cls")
            elif subopcion == 3:
                biblioteca.ver_libros_disponibles()
                os.system("cls")
            elif subopcion == 4:  # Opción para prestar libro
                titulo = input("Ingrese el título del libro que desea prestar: ")
                id_cliente = input("Ingrese el ID del cliente: ")
                biblioteca.prestar_libro(titulo, id_cliente)
                os.system("cls")
            else:
                print("Opción no válida.")
                input()
            os.system("cls")

        elif opcion == 3:
            titulo = input("Ingrese el título del libro a buscar: ")
            biblioteca.buscar_libro(titulo)
            os.system("cls")

        elif opcion == 4:
            id_cliente = input("Ingrese el ID del cliente: ")
            biblioteca.ver_historial_cliente(id_cliente)
            os.system("cls")

        elif opcion == 5:
            biblioteca.ver_libros_prestados()
            os.system("cls")

        elif opcion == 0:
            print("Gracias por usar la aplicación.")
            break

        else:
            print("Opción no válida.")
            input()
            os.system("cls")

menu()
