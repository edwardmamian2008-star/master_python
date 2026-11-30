from vehiculo import Vehiculo

carro = Vehiculo("Amarillo", "renault","Clio", 150 , 200, 4)
carro1 = Vehiculo("Rojo", "Seat","panda", 234 , 345, 4)
carro2 = Vehiculo("Gris", "Citroen","xara", 100 , 453, 4)
carro3= Vehiculo("Morado", "Mercedes","clase A", 343 , 345, 4)

print(carro.getInfo())
print(carro1.getInfo())
print(carro2.getInfo())
print(carro3.getInfo())


# detectar tipodo
if type(carro3) == Vehiculo:
    print("Es un objeto correcto")
else:
    print("No es un objeto correcto")


# visivilidad
print(carro.soy_publico)
#print(carro.__soy_privado)
print(carro.getPrivado())