class Videojuego:
    def __init__(self, codigo, nombre, plataforma, precio, cantidad):
        self.codigo = codigo
        self.nombre = nombre
        self.plataforma = plataforma
        self.__precio = precio
        self.__cantidad = cantidad
        self.vendidos = 0

    def get_precio(self):
        return self.__precio

    def get_cantidad(self):
        return self.__cantidad

    def mostrar_info(self):

        print(f"""
            Código: {self.codigo}
            Nombre: {self.nombre}
            Plataforma: {self.plataforma}
            Precio: ${self.__precio}
            Cantidad: {self.__cantidad}
            Vendidos: {self.vendidos}
        """)

    def cambiar_precio(self, nuevo_precio):

        if nuevo_precio <= 0:
            return False

        self.__precio = nuevo_precio
        return True

    def agregar_stock(self, cantidad):

        if cantidad <= 0:
            return False

        self.__cantidad += cantidad
        return True

    def vender(self, cantidad):

        if cantidad <= 0:
            return False, "La cantidad debe ser mayor a cero."

        if cantidad > self.__cantidad:
            return False, "Inventario insuficiente."

        self.__cantidad -= cantidad
        self.vendidos += cantidad

        subtotal = self.__precio * cantidad
        descuento = 0
        total_final = subtotal
        

        # Descuento del 10%
        if subtotal >= 500000:
            descuento = subtotal * 0.10
            total_final = subtotal - descuento



        return True, {
            "subtotal": subtotal,
            "descuento": descuento,
            "total": total_final
        }

class TiendaVideojuegos:
    def __init__(self):
        self.videojuegos = {}
        self.historial_ventas = []
        self.cargar_datos_iniciales()

    def cargar_datos_iniciales(self):

        juegos = [
            Videojuego("VG001", "FIFA 26", "PlayStation 5", 250000, 10),
            Videojuego("VG002", "Zelda: Breath of the Wild", "Nintendo Switch", 220000, 5),
            Videojuego("VG003", "Forza Horizon 5", "Xbox Series X", 210000, 8)
        ]

        for juego in juegos:
            self.videojuegos[juego.codigo] = juego

    def agregar_videojuego(self):
        codigo = input("Ingrese código: ").upper()

        if codigo in self.videojuegos:
            print("Ese código ya existe.")
            return

        nombre = input("Ingrese nombre: ")
        plataforma = input("Ingrese plataforma: ")

        precio = float(input("Ingrese precio: "))
        cantidad = int(input("Ingrese cantidad: "))

        if precio <= 0 or cantidad <= 0:
            print("Precio y cantidad deben ser mayores a cero.")
            return

        nuevo_juego = Videojuego(
            codigo,
            nombre,
            plataforma,
            precio,
            cantidad
        )

        self.videojuegos[codigo] = nuevo_juego

        print("Videojuego agregado correctamente.")

    def mostrar_inventario(self):

        if not self.videojuegos:
            print("No hay videojuegos registrados.")
            return

        print("\n===== INVENTARIO =====")

        for juego in self.videojuegos.values():
            juego.mostrar_info()

    def buscar_videojuego_por_codigo(self):
        codigo = input("Ingrese código: ").upper()

        juego = self.videojuegos.get(codigo)

        if juego:
            juego.mostrar_info()
        else:
            print("Videojuego no encontrado.")

    def buscar_videojuego_por_plataforma(self):

        plataforma = input("Ingrese plataforma: ").lower()

        encontrados = False

        for juego in self.videojuegos.values():

            if plataforma in juego.plataforma.lower():

                juego.mostrar_info()
                encontrados = True

        if not encontrados:
            print("No hay videojuegos en esa plataforma.")

    def actualizar_precio(self):
        
        codigo = input("Ingrese código: ").upper()

        juego = self.videojuegos.get(codigo)

        if not juego:
            print("Videojuego no encontrado.")
            return

        nuevo_precio = float(input("Ingrese nuevo precio: "))

        # La tienda delega al videojuego
        actualizado = juego.cambiar_precio(nuevo_precio)

        if actualizado:
            print("Precio actualizado correctamente.")
        else:
            print("Precio inválido.")

    def registrar_venta(self):
        codigo = input("Ingrese código del videojuego: ").upper()

        juego = self.videojuegos.get(codigo)

        if not juego:
            print("El videojuego no existe.")
            return

        cantidad = int(input("Ingrese cantidad a vender: "))

        # La tienda delega la venta al videojuego
        exito, resultado = juego.vender(cantidad)

        if not exito:
            print(resultado)
            return

        subtotal = resultado["subtotal"]
        descuento = resultado["descuento"]
        total = resultado["total"]

        venta = {
            "codigo": juego.codigo,
            "nombre": juego.nombre,
            "cantidad": cantidad,
            "subtotal": subtotal,
            "descuento": descuento,
            "total": total
        }

        self.historial_ventas.append(venta)

        print("\n===== FACTURA =====")
        print(f"Juego: {juego.nombre}")
        print(f"Precio unitario: ${juego.get_precio()}")
        print(f"Cantidad: {cantidad}")
        print(f"Subtotal: ${subtotal}")
        print(f"Descuento: ${descuento}")
        print(f"Total final: ${total}")

    def mostrar_estadisticas(self):
        if not self.videojuegos:
            print("No hay videojuegos registrados.")
            return

        total_juegos = len(self.videojuegos)

        valor_inventario = 0
        suma_precios = 0

        juego_mas_costoso = None
        juego_mayor_stock = None
        juego_mas_vendido = None

        for juego in self.videojuegos.values():

            valor_inventario += (
                juego.get_precio() * juego.get_cantidad()
            )

            suma_precios += juego.get_precio()

            if (
                juego_mas_costoso is None or
                juego.get_precio() > juego_mas_costoso.get_precio()
            ):
                juego_mas_costoso = juego

            if (
                juego_mayor_stock is None or
                juego.get_cantidad() > juego_mayor_stock.get_cantidad()
            ):
                juego_mayor_stock = juego

            if (
                juego_mas_vendido is None or
                juego.vendidos > juego_mas_vendido.vendidos
            ):
                juego_mas_vendido = juego

        promedio_precios = suma_precios / total_juegos

        print("\n===== ESTADÍSTICAS =====")

        print(f"Total videojuegos: {total_juegos}")

        print(f"Valor inventario: ${valor_inventario}")

        print(f"Promedio precios: ${promedio_precios:.2f}")

        print(f"""
            Juego más costoso:
            {juego_mas_costoso.nombre}
            Precio: ${juego_mas_costoso.get_precio()}
        """)

        print(f"""
            Juego con mayor stock:
            {juego_mayor_stock.nombre}
            Cantidad: {juego_mayor_stock.get_cantidad()}
        """)

        print(f"""
            Juego más vendido:
            {juego_mas_vendido.nombre}
            Vendidos: {juego_mas_vendido.vendidos}
        """)

    def eliminar_videojuego(self):
        codigo = input("Ingrese código: ").upper()

        if codigo in self.videojuegos:

            del self.videojuegos[codigo]

            print("Videojuego eliminado correctamente.")

        else:
            print("Videojuego no encontrado.")
    
    def mostrar_inventario_bajo(self):

        encontrados = False

        for juego in self.videojuegos.values():

            if juego.get_cantidad() < 3:

                juego.mostrar_info()
                encontrados = True

        if not encontrados:
            print("No hay videojuegos con inventario bajo.")

    def mostrar_historial_ventas(self):

        if not self.historial_ventas:
            print("No hay ventas registradas.")
            return

        print("\n===== HISTORIAL DE VENTAS =====")

        for venta in self.historial_ventas:

            print(f"""
                Juego: {venta['nombre']}
                Cantidad: {venta['cantidad']}
                Total: ${venta['total']}
            """)
    def menu(self):
        opcion = ""
        while opcion != "11":
            print("\n--- Menú Tienda de Videojuegos ---")
            print("1. Agregar videojuego")
            print("2. Mostrar inventario")
            print("3. Buscar videojuego por código")
            print("4. Actualizar precio")
            print("5. Registrar venta")
            print("6. Mostrar estadísticas")
            print("7. Eliminar videojuego")
            print("8. Buscar videojuego por plataforma")
            print("9. Mostrar inventario bajo")
            print("10. Mostrar historial de ventas")
            print("11. Salir")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                self.agregar_videojuego()

            elif opcion == "2":
                self.mostrar_inventario()

            elif opcion == "3":
                self.buscar_videojuego_por_codigo()

            elif opcion == "4":
                self.actualizar_precio()

            elif opcion == "5":
                self.registrar_venta()

            elif opcion == "6":
                self.mostrar_estadisticas()

            elif opcion == "7":
                self.eliminar_videojuego()

            elif opcion == "8":
                self.buscar_videojuego_por_plataforma()

            elif opcion == "9":
                self.mostrar_inventario_bajo()

            elif opcion == "10":
                self.mostrar_historial_ventas()

            elif opcion == "11":
                print("Saliendo del sistema...")

            else:
                print("Opción inválida.")

# =========================================
# Iniciar Programa
# =========================================
if __name__ == "__main__":

    tienda = TiendaVideojuegos()

    tienda.menu()