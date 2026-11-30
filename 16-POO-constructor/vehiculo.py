
class Vehiculo:
    # Atributos o propiedades
    color = "Red"
    marca = "Ferrari"
    modelo = "Aventador"
    velocidad = 300
    caballaje = 500
    plazas = 2

    soy_publico = "hola, soy atributo publico"
    __soy_privado = "privado"

    def __init__(self, color, marca, modelo, velocidad, caballaje, plazas):
        self.color = color
        self.marca = marca
        self.modelo = modelo
        self.velocidad = velocidad
        self.caballaje = caballaje
        self.plazas = plazas

    # Metodos

    def getPrivado(self):
        return self.__soy_privado

    def setColor(self, color):
        self.color = color

    def getcolor(self):
        return self.color

    def setModelo(self, modelo):
        self.modelo = modelo

    def getModelo(self):
        return self.modelo

    def setMarca(self, marca):
        self.marca = marca

    def getMarca(self):
        return self.marca

    def acelerar(self):
        self.velocidad += 1

    def frenar(self):
        self.velocidad -= 1

    def getVelocidad(self):
        return self.velocidad

    def getInfo(self):
        info = "--------Informacion del Vehiculo--------"
        info += "\n Color : " + self.getcolor()
        info += "\n Marca : " + self.getMarca()
        info += "\n Modelo : " + self.getModelo()
        info += "\n Velocidad : " + str(self.getVelocidad())

        return info

# fin clase    