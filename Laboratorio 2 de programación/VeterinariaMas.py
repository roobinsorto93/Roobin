class Mascota:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.especie = "Mascota"
    
    def mostrar_informacion(self):
        print(f"\n--- Información de {self.nombre} ---")
        print(f"Especie: {self.especie}")
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
    
    def hacer_sonido(self):
        return "Hace un sonido genérico"

class Perro(Mascota):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.especie = "Perro"
        self.raza = raza
        self.vacunado = False
    
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Raza: {self.raza}")
        print(f"Vacunado: {'Sí' if self.vacunado else 'No'}")
        print(f"Sonido: {self.hacer_sonido()}")
    
    def hacer_sonido(self):
        return "¡Guau guau!"
    
    def vacunar(self):
        self.vacunado = True
        print(f"{self.nombre} ha sido vacunado")

class Gato(Mascota):
    def __init__(self, nombre, edad, color):
        super().__init__(nombre, edad)
        self.especie = "Gato"
        self.color = color
        self.castrado = False
    
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Color: {self.color}")
        print(f"Castrado: {'Sí' if self.castrado else 'No'}")
        print(f"Sonido: {self.hacer_sonido()}")
    
    def hacer_sonido(self):
        return "¡Miau miau!"
    
    def castrar(self):
        self.castrado = True
        print(f"{self.nombre} ha sido castrado")

class ClinicaVeterinaria:
    def __init__(self):
        self.mascotas = []
    
    def registrar_mascota(self, mascota):
        self.mascotas.append(mascota)
        print(f"\n {mascota.nombre} ({mascota.especie}) ha sido registrado/a en la clínica")
    
    def mostrar_todas_mascotas(self):
        print("\n" + "="*50)
        print("        REGISTRO DE MASCOTAS DE LA CLÍNICA")
        print("="*50)
        
        if not self.mascotas:
            print("No hay mascotas registradas")
            return
        
        for i, mascota in enumerate(self.mascotas, 1):
            print(f"\n{i}. {mascota.especie}: {mascota.nombre} ({mascota.edad} años)")
    
    def buscar_mascota(self, nombre):
        for mascota in self.mascotas:
            if mascota.nombre.lower() == nombre.lower():
                return mascota
        return None
    
    def mostrar_info_mascota(self, nombre):
        mascota = self.buscar_mascota(nombre)
        if mascota:
            mascota.mostrar_informacion()
        else:
            print(f"\n No se encontró ninguna mascota con el nombre '{nombre}'")

def main():
    clinica = ClinicaVeterinaria()
    
    print("¡Bienvenido al Sistema de Gestión de la Clínica Veterinaria! 🐾")
    
    while True:
        print("\n" + "="*50)
        print("              MENÚ PRINCIPAL")
        print("="*50)
        print("1. Registrar nueva mascota")
        print("2. Mostrar todas las mascotas registradas")
        print("3. Ver información detallada de una mascota")
        print("4. Vacunar a un perro")
        print("5. Castrar a un gato")
        print("6. Salir")
        print("="*50)
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            print("\n--- Registrar Nueva Mascota ---")
            print("Tipos disponibles: Perro, Gato")
            
            tipo = input("Tipo de mascota: ").strip().lower()
            nombre = input("Nombre: ").strip()
            
            try:
                edad = int(input("Edad (años): "))
                
                if tipo == "perro":
                    raza = input("Raza: ").strip()
                    nueva_mascota = Perro(nombre, edad, raza)
                    clinica.registrar_mascota(nueva_mascota)
                
                elif tipo == "gato":
                    color = input("Color: ").strip()
                    nueva_mascota = Gato(nombre, edad, color)
                    clinica.registrar_mascota(nueva_mascota)
                
                else:
                    print(" Solo atendemos perros y gatos por el momento")
            
            except ValueError:
                print(" Error: La edad debe ser un número entero")
        
        elif opcion == "2":
            clinica.mostrar_todas_mascotas()
        
        elif opcion == "3":
            nombre = input("Nombre de la mascota: ").strip()
            clinica.mostrar_info_mascota(nombre)
        
        elif opcion == "4":
            nombre = input("Nombre del perro a vacunar: ").strip()
            mascota = clinica.buscar_mascota(nombre)
            if mascota:
                if isinstance(mascota, Perro):
                    mascota.vacunar()
                else:
                    print(f" {mascota.nombre} no es un perro")
            else:
                print(f" No se encontró ninguna mascota con el nombre '{nombre}'")
        
        elif opcion == "5":
            nombre = input("Nombre del gato a castrar: ").strip()
            mascota = clinica.buscar_mascota(nombre)
            if mascota:
                if isinstance(mascota, Gato):
                    mascota.castrar()
                else:
                    print(f"  {mascota.nombre} no es un gato")
            else:
                print(f"  No se encontró ninguna mascota con el nombre '{nombre}'")
        
        elif opcion == "6":
            print("¡Gracias por usar el sistema de la clínica veterinaria! 🐕🐈")
            break
        
        else:
            print("  Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    main()