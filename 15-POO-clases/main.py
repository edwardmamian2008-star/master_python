# programacion orientada a objetos (POO - OOP)
# definir una clase (molde para crear mas objetos de ese mismo tipo )
# (vehiculo ) con caractaristicas similares 

class Vehiculo:
    # atributos o propiedades (variables)
    # caracteristicas de vehiculo
    color = "Red"
    marca = "Ferrari"
    modelo = "Aventador"
    velocidad = 300
    caballaje = 500
    plazas = 2

    # metodos , son acciones que hace el objeto (vehiculo) funciones
    def setColor(self, color):
      self.color = color

    def getcolor(self):
       return self.color
    
    def setModelo(self, modelo):
       self.modelo = modelo

    def getModelo(self):
       return self.modelo 
    
    def acelerar(self):
      self.velocidad += 1

    def frenar(self):
       self.velocidad -= 1

    def getVelocidad(self):
       return self.velocidad

# fin definacion de clase 
# crear objetos / instanciar clase 

vehiculo = Vehiculo()

print("VEHICULO 1")

vehiculo.setColor("amarillo")
vehiculo.setModelo("lagarto")

print(vehiculo.marca, vehiculo.getModelo(), vehiculo.getcolor())
print("velocidad actual : ", vehiculo.getVelocidad())


vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.acelerar()

print("velocidad nueva : ", vehiculo.getVelocidad())

print("------------------------------------")
#crear mas objetos

vehiculo2 = Vehiculo()
vehiculo2.setColor("verde")
vehiculo2.setModelo("Gallardo")

print("Vehiculo 2: ")
print(vehiculo2.marca,vehiculo2.getModelo(),vehiculo2.getcolor())