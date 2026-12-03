class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
    def presentarse(self):
        print(f"Hola, soy {self.nombre} y soy un {self.especie}")

    def cumplir_anios(self):
        self.edad += 1
        print(f"{self.nombre} ahora tiene {self.edad} años")

perro = Mascota("Firulais", "perro", 3)
gato = Mascota("Michi", "gato", 2)

perro.presentarse()
gato.presentarse()

print("\nReto Final")
mascota_reto = Mascota("Firulais", "perro", 2)
mascota_reto.cumplir_anios()
mascota_reto.cumplir_anios()


class Mascota:
    reino = "Animal"
    total_mascotas = 0

    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie
        Mascota.total_mascotas += 1

    def mostrar_total(self):
        print(f"Hay {Mascota.total_mascotas} mascotas registradas")


m1 = Mascota("Firulais", "perro")
m2 = Mascota("Michi", "gato")
m3 = Mascota("Piolín", "pájaro")

print("Total de mascotas:", Mascota.total_mascotas)
print(m1.reino, m2.reino)
print(m1.nombre, m2.nombre, m3.nombre)

m1.mostrar_total()

#EJERCICIO 3
class Mascota:
    def __init__(self, nombre, dueno, edad, peso):
        self.nombre = nombre
        self._dueno = dueno
        self.__edad = edad
        self.__peso = peso

    def get_edad(self):
        return self.__edad

    def set_edad(self, nueva_edad):
        if nueva_edad >= 0:
            self.__edad = nueva_edad
        else:
            print("Error: la edad no puede ser negativa")

    def get_peso(self):
        return self.__peso

    def set_peso(self, nuevo_peso):
        if nuevo_peso > 0 and nuevo_peso <= 100:
            self.__peso = nuevo_peso
        else:
            print("Error: el peso debe ser mayor que 0 y maximo 100 kg")


m = Mascota("Firulais", "Ana", 3, 20)

print(m.nombre)
print(m._dueno)
m.set_edad(-5)
m.set_edad(4)
print(m.get_edad())


m.set_peso(150)
m.set_peso(25)
print(m.get_peso())

#EJERCICIO 4

