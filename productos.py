# -----------------------------
# Interfaz de usuario (productos.py)
# -----------------------------

import time
from colorama import Fore, Style, init
from proyecto_final import (
    crear_tabla, visualizar_productos,
    eliminar_producto, buscar_producto,
    reporte_bajo_stock, actualizar_producto_con_valores, registrar_producto_con_validacion
)
import sqlite3 

# Inicializar colorama
init(autoreset=True)

def menu():
    """Menú principal de la aplicación."""
    crear_tabla()  # Asegura que la tabla exista antes de empezar

    while True:
        print(Fore.BLUE + Style.BRIGHT + "\n=== MENÚ PRINCIPAL ===")
        print("1. Registrar producto")
        print("2. Visualizar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar producto")
        print("6. Reporte de bajo stock")
        print("0. Salir")

        opcion = input(Fore.YELLOW + "Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ").title()
            descripcion = input("Descripción: ").title()
            try:
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))
            except ValueError:
                print(Fore.RED + "❌ Cantidad y precio deben ser numéricos.")
                continue
            categoria = input("Categoría: ").title()
            registrar_producto_con_validacion(nombre, descripcion, cantidad, precio, categoria) 
            time.sleep(1)  # pausa tras registrar

        elif opcion == "2":
            visualizar_productos()
            input("Presione Enter para continuar...")  # pausa tras visualizar

        elif opcion == "3":
            id_prod = input("ID del producto a actualizar: ").int()
            if not id_prod.isdigit():
                print(Fore.RED + "❌ Debe ingresar un número válido para el ID.")
                continue
            id_prod = int(id_prod)
            nombre = input("Nuevo nombre (dejar vacío para no cambiar): ").title()
            descripcion = input("Nueva descripción (dejar vacío para no cambiar): ").title()

            cantidad_input = input("Nueva cantidad (dejar vacío para no cambiar): ").strip()
            cantidad = int(cantidad_input) if cantidad_input.isdigit() else None

            precio_input = input("Nuevo precio (dejar vacío para no cambiar): ").strip()
            precio = None
            if precio_input:
                try:
                    precio = float(precio_input)
                except ValueError:
                    print(Fore.RED + "❌ El precio debe ser numérico.")
                    continue    
            categoria = input("Nueva categoría (dejar vacío para no cambiar): ").title()

            actualizar_producto_con_valores(id_prod, nombre, descripcion, cantidad, precio, categoria)
            time.sleep(1)  # pausa tras actualizar

        elif opcion == "4":
            try:
                id_prod = int(input("ID del producto a eliminar: "))
                eliminar_producto(id_prod)
                time.sleep(1)  # pausa tras eliminar
            except ValueError:
                print(Fore.RED + "❌ El ID debe ser numérico.")

        elif opcion == "5":
            criterio = input("Buscar por (id/nombre/categoria): ").title()
            if criterio == "Id":
                try:
                    id_prod = int(input("Ingrese ID: "))
                    buscar_producto(id=id_prod)
                    time.sleep(1)  # pausa tras búsqueda
                except ValueError:
                    print(Fore.RED + "❌ El ID debe ser numérico.")
            elif criterio == "Nombre":
                nombre_buscar = input("Ingrese nombre: ").title()
                buscar_producto(nombre=nombre_buscar)
                time.sleep(1)
            elif criterio == "Categoria":
                categoria_buscar = input("Ingrese categoría: ").title()
                buscar_producto(categoria=categoria_buscar)
                time.sleep(1)
            else:
                print(Fore.RED + "❌ Criterio inválido.")

        elif opcion == "6":
            try:
                limite = int(input("Ingrese límite de stock: "))
                reporte_bajo_stock(limite)
                time.sleep(1)  # pausa tras reporte
            except ValueError:
                print(Fore.RED + "❌ El límite debe ser numérico.")

        elif opcion == "0":
            print(Fore.GREEN + "👋 Saliendo del programa...")
            break

        else:
            print(Fore.RED + "❌ Opción inválida, intente nuevamente.")

# Punto de entrada
if __name__ == "__main__":
    menu()