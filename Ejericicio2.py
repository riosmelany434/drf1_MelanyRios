class Mascota:
    reino = "Animal"
    total_mascotas = 0

    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie
        Mascota.TotalMasc += 1

    def mostrar_total(self):
        print(f"Hay {Mascota.TotalMasc} mascotas registradas")
        
    def __del__(self):
        Mascota.TotalMasc


m1 = Mascota("Firulais", "perro")
m2 = Mascota("Michi", "gato")
m3 = Mascota("Piolín", "pájaro")

print("Total de mascotas:", Mascota.TotalMasc)
print(m1.reino, m2.reino)
print(m1.nombre, m2.nombre, m3.nombre)
m1.mostrar_total()

#