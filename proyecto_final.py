import sqlite3
import time
from colorama import Fore

# -----------------------------
# Funciones de base de datos
# -----------------------------

def crear_tabla():
    """Crea la base de datos y la tabla productos si no existen."""
    with sqlite3.connect("inventario.db") as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT
            )
        """)
        conn.commit()

def visualizar_productos():
    """Muestra todos los productos registrados con pausas para mejor lectura."""
    with sqlite3.connect("inventario.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM productos")
        productos = cursor.fetchall()

    if productos:
        print(Fore.CYAN + "\n📦 Lista de productos:")
        print("-" * 50)
        for p in productos:
            print(f"ID: {p[0]} | Nombre: {p[1]} | Descripcion: {p[2]} | Cantidad: {p[3]} | Precio: ${p[4]:.2f} | Categoría: {p[5]}")
            print("-" * 50)
            time.sleep(1)  # pausa entre productos
    else:
        print(Fore.YELLOW + "⚠️ No hay productos registrados.")

def buscar_producto(id=None, nombre=None, categoria=None):
    """Busca productos por ID, nombre o categoría con pausas para mejor lectura."""
    with sqlite3.connect("inventario.db") as conn:
        cursor = conn.cursor()
        if id:
            cursor.execute("SELECT * FROM productos WHERE id=?", (id,))
        elif nombre:
            cursor.execute("SELECT * FROM productos WHERE nombre LIKE ?", ('%' + nombre + '%',))
        elif categoria:
            cursor.execute("SELECT * FROM productos WHERE categoria LIKE ?", ('%' + categoria + '%',))
        productos = cursor.fetchall()

    if productos:
        print(Fore.CYAN + "\n🔎 Resultados de búsqueda:")
        print("-" * 50)
        for p in productos:
            print(f"ID: {p[0]} | Nombre: {p[1]} | Descripcion: {p[2]} | Cantidad: {p[3]} | Precio: ${p[4]:.2f} | Categoría: {p[5]}")
            print("-" * 50)
            time.sleep(1)
    else:
        print(Fore.YELLOW + "⚠️ No se encontraron productos.")

def reporte_bajo_stock(limite):
    """Genera un reporte de productos con cantidad <= límite, con pausas."""
    with sqlite3.connect("inventario.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (limite,))
        productos = cursor.fetchall()

    if productos:
        print(Fore.MAGENTA + f"\n📉 Productos con stock menor o igual a {limite}:")
        print("-" * 50)
        for p in productos:
            print(f"ID: {p[0]} | Nombre: {p[1]} | Cantidad: {p[3]} | Precio: ${p[4]:.2f}")
            print("-" * 50)
            time.sleep(1)
    else:
        print(Fore.YELLOW + "⚠️ No hay productos con bajo stock.")

def actualizar_producto_con_valores(id, nombre=None, descripcion=None, cantidad=None, precio=None, categoria=None):
    """
    Actualiza un producto manteniendo los valores actuales si el usuario deja campos vacíos.
    """
    with sqlite3.connect("inventario.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM productos WHERE id=?", (id,))
        producto = cursor.fetchone()

        if not producto:
            print(Fore.RED + "❌ No se encontró el producto con ese ID.")
            time.sleep(1)
            return

        # Mantener valores actuales si el usuario no ingresó nada
        nombre = nombre if nombre else producto[1]
        descripcion = descripcion if descripcion else producto[2]
        cantidad = cantidad if cantidad is not None else producto[3]
        precio = precio if precio is not None else producto[4]
        categoria = categoria if categoria else producto[5]

        cursor.execute("""
            UPDATE productos
            SET nombre=?, descripcion=?, cantidad=?, precio=?, categoria=?
            WHERE id=?
        """, (nombre, descripcion, cantidad, precio, categoria, id))
        conn.commit()

        if cursor.rowcount == 0:
            print(Fore.RED + "❌ No se pudo actualizar el producto.")
            time.sleep(1)
        else:
            print(Fore.GREEN + "✅ Producto actualizado correctamente.")
            time.sleep(1)

def registrar_producto_con_validacion(nombre, descripcion, cantidad, precio, categoria):
    """
    Registra un producto validando campos obligatorios y evitando duplicados.
    """
    # Validaciones básicas
    if not nombre.strip():
        print(Fore.RED + "❌ El nombre del producto es obligatorio.")
        return
    if cantidad is None or cantidad < 0:
        print(Fore.RED + "❌ La cantidad debe ser un número válido mayor o igual a 0.")
        return
    if precio is None or precio < 0:
        print(Fore.RED + "❌ El precio debe ser un número válido mayor o igual a 0.")
        return

    with sqlite3.connect("inventario.db") as conn:
        cursor = conn.cursor()

        # Verificar si ya existe un producto con el mismo nombre y categoría
        cursor.execute("""
            SELECT * FROM productos WHERE nombre=? AND categoria=?
        """, (nombre, categoria))
        existente = cursor.fetchone()

        if existente:
            print(Fore.YELLOW + "⚠️ El producto ya existe en la lista. No se registró duplicado.")
            return

        # Insertar nuevo producto
        cursor.execute("""
            INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))
        conn.commit()

    print(Fore.GREEN + "✅ Producto registrado exitosamente.")
    time.sleep(1)

def eliminar_producto(id):
    """
    Elimina un producto mostrando sus datos antes y pidiendo confirmación.
    """
    with sqlite3.connect("inventario.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM productos WHERE id=?", (id,))
        producto = cursor.fetchone()

        if not producto:
            print(Fore.RED + "❌ No se encontró el producto con ese ID.")
            time.sleep(1)
            return

        # Mostrar producto antes de borrarlo
        print(Fore.YELLOW + "\n📦 Producto a eliminar:")
        print("-" * 50)
        print(f"ID: {producto[0]} | Nombre: {producto[1]} | Cantidad: {producto[3]} | Precio: ${producto[4]:.2f} | Categoría: {producto[5]}")
        print("-" * 50)

        confirmar = input(Fore.RED + "⚠️ ¿Está seguro que desea eliminar este producto? (s/n): ").lower()
        if confirmar == "s":
            cursor.execute("DELETE FROM productos WHERE id=?", (id,))
            conn.commit()
            print(Fore.GREEN + "✅ Producto eliminado correctamente.")
        else:
            print(Fore.CYAN + "ℹ️ Operación cancelada, el producto no fue eliminado.")

        time.sleep(1)