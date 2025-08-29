class Producto:
    def __init__(self, nombre, talla, cantidad):
        self.nombre = nombre
        self.talla = talla
        self.cantidad = cantidad
        self.precio = 0 
        self.categoria = "General"  
    
    def vender(self, cantidad_vendida):
        if cantidad_vendida <= self.cantidad:
            self.cantidad -= cantidad_vendida
            print(f"Se vendieron {cantidad_vendida} unidades de {self.nombre} talla {self.talla}")
            return True
        else:
            print(f"No hay suficiente stock. Solo quedan {self.cantidad} unidades")
            return False
    
    def actualizar_stock(self, nueva_cantidad):
        self.cantidad = nueva_cantidad
        print(f"Stock de {self.nombre} talla {self.talla} actualizado a {nueva_cantidad}")
    
    def mostrar_info(self):
        print(f"Producto: {self.nombre} | Talla: {self.talla} | Cantidad: {self.cantidad}")
        if hasattr(self, 'precio') and self.precio > 0:
            print(f"Precio: ${self.precio}")
        if hasattr(self, 'descuento_mayorista'):
            print(f"Descuento para mayoristas: {self.descuento_mayorista}%")
        if hasattr(self, 'en_rebajas') and self.en_rebajas:
            print("¡Este producto está en rebajas!")

class Tienda:
    def __init__(self):
        self.inventario = []
    
    def agregar_producto(self, producto):
        self.inventario.append(producto)
        print(f"Producto {producto.nombre} agregado al inventario")
    
    def buscar_producto(self, nombre, talla):
        for producto in self.inventario:
            if producto.nombre.lower() == nombre.lower() and producto.talla == talla:
                return producto
        return None
    
    def mostrar_inventario(self):
        print("\n--- INVENTARIO DE LA TIENDA ---")
        for producto in self.inventario:
            producto.mostrar_info()
            print("-" * 30)
    
    def vender_producto(self, nombre, talla, cantidad):
        producto = self.buscar_producto(nombre, talla)
        if producto:
            return producto.vender(cantidad)
        else:
            print("Producto no encontrado en el inventario")
            return False
    
    def aplicar_descuento_mayorista(self, porcentaje):
        for producto in self.inventario:
            producto.descuento_mayorista = porcentaje
        print(f"Descuento para mayoristas del {porcentaje}% aplicado a todos los productos")
    
    def marcar_rebajas(self, categoria, porcentaje_descuento):
      
        print(f"Productos de {categoria} marcados con {porcentaje_descuento}% de descuento por temporada de rebajas")
        

def main():
    tienda = Tienda()
    
    print("¡Bienvenido al Sistema de Gestión de la Tienda de Ropa!")
    
    while True:
        print("\n" + "="*50)
        print("1. Agregar nuevo producto")
        print("2. Mostrar inventario")
        print("3. Vender producto")
        print("4. Actualizar stock")
        print("5. Aplicar descuento para mayoristas")
        print("6. Iniciar temporada de rebajas")
        print("7. Salir")
        print("="*50)
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            nombre = input("Nombre del producto: ").strip()
            talla = input("Talla: ").strip()
            try:
                cantidad = int(input("Cantidad disponible: "))
                precio = float(input("Precio (opcional, presione Enter para omitir): ") or 0)
                
                nuevo_producto = Producto(nombre, talla, cantidad)
                if precio > 0:
                    nuevo_producto.precio = precio
                
                tienda.agregar_producto(nuevo_producto)
            except ValueError:
                print("Error: La cantidad debe ser un número entero")
        
        elif opcion == "2":
            tienda.mostrar_inventario()
        
        elif opcion == "3":
            nombre = input("Nombre del producto a vender: ").strip()
            talla = input("Talla: ").strip()
            try:
                cantidad = int(input("Cantidad a vender: "))
                tienda.vender_producto(nombre, talla, cantidad)
            except ValueError:
                print("Error: La cantidad debe ser un número entero")
        
        elif opcion == "4":
            nombre = input("Nombre del producto a actualizar: ").strip()
            talla = input("Talla: ").strip()
            try:
                nueva_cantidad = int(input("Nueva cantidad: "))
                producto = tienda.buscar_producto(nombre, talla)
                if producto:
                    producto.actualizar_stock(nueva_cantidad)
                else:
                    print("Producto no encontrado")
            except ValueError:
                print("Error: La cantidad debe ser un número entero")
        
        elif opcion == "5":
            try:
                porcentaje = float(input("Porcentaje de descuento para mayoristas: "))
                tienda.aplicar_descuento_mayorista(porcentaje)
            except ValueError:
                print("Error: El porcentaje debe ser un número")
        
        elif opcion == "6":
            categoria = input("Categoría para rebajas (ej. 'Verano', 'Invierno'): ").strip()
            try:
                descuento = float(input("Porcentaje de descuento por rebajas: "))
                tienda.marcar_rebajas(categoria, descuento)
               
            except ValueError:
                print("Error: El porcentaje debe ser un número")
        
        elif opcion == "7":
            print("¡Gracias por usar el sistema de gestión! Hasta pronto. ")
            break
        
        else:
            print(" Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    main()