import datetime

class Cliente:
    def __init__(self, nombre, bebida_favorita):
        self.nombre = nombre
        self.bebida_favorita = bebida_favorita
        self.visitas = 1  
        self.historial_pedidos = [{"fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), 
                                  "bebida": bebida_favorita}]
    
    def agregar_visita(self, bebida=None):
        """Agrega una nueva visita al cliente"""
        self.visitas += 1
        bebida_pedida = bebida if bebida else self.bebida_favorita
        self.historial_pedidos.append({
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "bebida": bebida_pedida
        })
    
    def mostrar_informacion(self):
        """Muestra la información básica del cliente"""
        print(f"\n--- Información de {self.nombre} ---")
        print(f"Bebida favorita: {self.bebida_favorita}")
        print(f"Visitas totales: {self.visitas}")
        self.mostrar_beneficios()
    
    def mostrar_beneficios(self):
        """Muestra los beneficios según el número de visitas"""
        print("\nBeneficios disponibles:")
        
        if self.visitas >= 10:
            print(" ¡Nivel Oro! - Bebida gratis + Postre gratis")
        elif self.visitas >= 5:
            print(" ¡Nivel Plata! - Bebida gratis")
        elif self.visitas >= 3:
            print(" ¡Nivel Bronce! - 20% de descuento")
        else:
            print("Sigue visitándonos para obtener beneficios")
    
    def mostrar_historial(self):
        """Muestra el historial completo de pedidos"""
        print(f"\n--- Historial de pedidos de {self.nombre} ---")
        for i, pedido in enumerate(self.historial_pedidos, 1):
            print(f"{i}. {pedido['fecha']} - {pedido['bebida']}")

def main():
    clientes = {}
    
    print("¡Bienvenido al Sistema de Clientes Frecuentes! ")
    
    while True:
        print("\n" + "="*50)
        print("1. Registrar nueva visita")
        print("2. Mostrar información de cliente")
        print("3. Mostrar historial de pedidos")
        print("4. Salir")
        print("="*50)
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            nombre = input("Ingrese su nombre: ").strip()
            bebida_favorita = input("Ingrese su bebida favorita: ").strip()
            
            if nombre in clientes:
              
                cliente = clientes[nombre]
                cambiar_bebida = input(f"¿Pedir {bebida_favorita}? (s/n): ").lower().strip()
                if cambiar_bebida == 'n':
                    bebida_pedida = input("¿Qué bebida desea hoy?: ").strip()
                    cliente.agregar_visita(bebida_pedida)
                else:
                    cliente.agregar_visita()
                
                print(f"Bienvenido de nuevo, {nombre}! Visita #{cliente.visitas}")
            else:
              
                clientes[nombre] = Cliente(nombre, bebida_favorita)
                print(f"Bienvenido, {nombre} Se ha registrado su primera visita.")
            
        elif opcion == "2":
            nombre = input("Ingrese el nombre del cliente: ").strip()
            if nombre in clientes:
                clientes[nombre].mostrar_informacion()
            else:
                print(" Cliente no encontrado.")
        
        elif opcion == "3":
            nombre = input("Ingrese el nombre del cliente: ").strip()
            if nombre in clientes:
                clientes[nombre].mostrar_historial()
            else:
                print(" Cliente no encontrado")
        
        elif opcion == "4":
            print("¡Gracias por usar el sistema! Hasta pronto. ")
            break
        
        else:
            print(" Opción no válida. Intente nuevamente.")

if __name__ == "main":
    main()
    