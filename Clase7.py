#Práctica clases

class Personaje():
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido
mipersonaje = Personaje("Lionel","Messi")
print(f"Mi personaje es {mipersonaje.nombre} {mipersonaje.apellido}")

class Dinosaurio():
    def __init__(self, nombre):
        self.nombre = nombre
velociraptor = Dinosaurio("velociraptor")
tiranosaurio = Dinosaurio("tiranosaurio")
braquiosaurio = Dinosaurio("braquiosaurio")
print(f"Mis dinosaurios son {velociraptor.nombre}, {tiranosaurio.nombre} y {braquiosaurio.nombre}")

class Plataformastreaming():
    def __init__(self, nombre):
        self.nombre = nombre
Netflix = Plataformastreaming("Netflix")
Hbo_max = Plataformastreaming("Hbo_max")
Amazon_prime = Plataformastreaming("Amazon_prime")
print(f"Las plataformas son {Netflix.nombre}, {Hbo_max.nombre} y {Amazon_prime.nombre}")

#Práctica atributos

class Casa():
    def __init__(self, color, cantidad):
        self.color = color
        self.cantidad = cantidad
micasablanca = Casa("blanca","4")
print(f"La casa es {micasablanca.color} y tiene {micasablanca.cantidad} pisos")

class Cubo():
    caras = 6
    def __init__(self, color):
        self.color = color
cuborojo = Cubo("rojo")
print(f"El cubo es {cuborojo.color} y tiene {Cubo.caras} caras")

class Personaje2():
    real = False
    def __init__(self, especie, magico, edad):
        self.especie = especie
        self.magico = magico
        self.edad = edad
Harry_Potter = Personaje2("humano", "magico", "17")
print(f"Harry_Potter es {Harry_Potter.especie}, es {Harry_Potter.magico} y tiene {Harry_Potter.edad} años")

#Práctica métodos

class Perro():
    def __init__(self, nombre):
        self.nombre = nombre
    def ladrar(self):
        print("Guau!")
miperro = Perro("Apolo")
print(f"Mi perro {miperro.nombre} hace")
miperro.ladrar()

class Mago():
    def __init__(self, nombre):
        self.nombre = nombre
    def lanzar_hechizo(self):
        print("¡Abracadabra!")
merlin = Mago("Merlín")
print(f"El mago {merlin.nombre} lanza un hechizo:")
merlin.lanzar_hechizo()

class Alarma():
    def __init__(self, color):
        self.color = color
    def postergar(self, minutos):
        print(f"La alarma {despertador.color} ha sido postergada {minutos} minutos")
despertador= Alarma("roja")
despertador.postergar(10)
