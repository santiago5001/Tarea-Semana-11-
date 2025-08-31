import pickle
import os


class Producto:
    """
    Representa un producto individual con sus atributos.
    """

    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id_producto = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"ID: {self.id_producto} | Nombre: {self.nombre} | Cantidad: {self.cantidad} | Precio: ${self.precio:.2f}"


class Inventario:
    """
    Gestiona la colección de productos y las operaciones del inventario.
    """

    def __init__(self, nombre_archivo='inventario.pkl'):
        self.nombre_archivo = nombre_archivo
        self.productos = self.cargar_inventario()

    def guardar_inventario(self):
        """Guarda el inventario en un archivo usando pickle."""
        with open(self.nombre_archivo, 'wb') as f:
            pickle.dump(self.productos, f)
        print("Inventario guardado correctamente.")

    def cargar_inventario(self):
        """Carga el inventario desde un archivo o crea uno nuevo."""
        if os.path.exists(self.nombre_archivo):
            with open(self.nombre_archivo, 'rb') as f:
                return pickle.load(f)
        return {}

    def añadir_producto(self, producto):
        """Añade un nuevo producto al inventario."""
        if producto.id_producto in self.productos:
            print("Error: El producto con este ID ya existe.")
        else:
            self.productos[producto.id_producto] = producto
            print(f"Producto '{producto.nombre}' añadido con éxito.")

    def eliminar_producto(self, id_producto):
        """Elimina un producto por su ID."""
        if id_producto in self.productos:
            del self.productos[id_producto]
            print(f"Producto con ID '{id_producto}' eliminado.")
        else:
            print("Error: Producto no encontrado.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        """Actualiza la cantidad y/o el precio de un producto."""
        if id_producto in self.productos:
            producto = self.productos[id_producto]
            if nueva_cantidad is not None:
                producto.cantidad = nueva_cantidad
            if nuevo_precio is not None:
                producto.precio = nuevo_precio
            print(f"Producto '{producto.nombre}' actualizado.")
        else:
            print("Error: Producto no encontrado.")

    def buscar_producto_por_id(self, id_producto):
        """Busca y devuelve un producto por su ID."""
        return self.productos.get(id_producto)

    def buscar_producto_por_nombre(self, nombre):
        """Busca productos por nombre (no sensible a mayúsculas/minúsculas)."""
        resultados = [p for p in self.productos.values() if nombre.lower() in p.nombre.lower()]
        return resultados

    def mostrar_productos(self):
        """Muestra todos los productos en el inventario."""
        if not self.productos:
            print("El inventario está vacío.")
        else:
            for producto in self.productos.values():
                print(producto)


def menu():
    """Muestra el menú de opciones y pide una elección."""
    print("\n--- Sistema de Gestión de Inventario ---")
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto por ID")
    print("5. Buscar productos por nombre")
    print("6. Mostrar todos los productos")
    print("7. Guardar y Salir")
    opcion = input("Elige una opción: ")
    return opcion


def main():
    """Función principal para la ejecución del programa."""
    inventario = Inventario()

    while True:
        opcion = menu()
        if opcion == '1':
            try:
                id_producto = input("ID del producto: ")
                nombre = input("Nombre del producto: ")
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))
                nuevo_producto = Producto(id_producto, nombre, cantidad, precio)
                inventario.añadir_producto(nuevo_producto)
            except ValueError:
                print("Error: Cantidad y precio deben ser números.")
        elif opcion == '2':
            id_producto = input("ID del producto a eliminar: ")
            inventario.eliminar_producto(id_producto)
        elif opcion == '3':
            try:
                id_producto = input("ID del producto a actualizar: ")
                nueva_cantidad_str = input("Nueva cantidad (dejar vacío si no aplica): ")
                nuevo_precio_str = input("Nuevo precio (dejar vacío si no aplica): ")

                nueva_cantidad = int(nueva_cantidad_str) if nueva_cantidad_str else None
                nuevo_precio = float(nuevo_precio_str) if nuevo_precio_str else None

                inventario.actualizar_producto(id_producto, nueva_cantidad, nuevo_precio)
            except ValueError:
                print("Error: Los valores de actualización no son válidos.")
        elif opcion == '4':
            id_producto = input("ID del producto a buscar: ")
            producto = inventario.buscar_producto_por_id(id_producto)
            if producto:
                print("Producto encontrado:")
                print(producto)
            else:
                print("Producto no encontrado.")
        elif opcion == '5':
            nombre = input("Nombre o parte del nombre a buscar: ")
            resultados = inventario.buscar_producto_por_nombre(nombre)
            if resultados:
                print("Productos encontrados:")
                for p in resultados:
                    print(p)
            else:
                print("No se encontraron productos con ese nombre.")
        elif opcion == '6':
            inventario.mostrar_productos()
        elif opcion == '7':
            inventario.guardar_inventario()
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, elige un número del 1 al 7.")


if __name__ == "__main__":
    main()