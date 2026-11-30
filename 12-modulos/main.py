"""
modules son funcionalidades ya hechas para reutilizar en nuestros programas, por ejemplo, si queremos hacer un programa que nos diga la fecha y hora actual podemos usar el módulo datetime que ya tiene esa funcionalidad.
en python hay muchos modulos que los podemos consultar en la documentación oficial de python https://docs.python.org/3/library/index.html

podemos conseguir modulos que ya vienen en el lenguaje 
modulos de internet , tambien crear nuestros propios modulos


# importar modulo propio 
import mimodulo # para importarlas todas las funciones

#print(mimodulo.holaMundo("Juan"))
print(mimodulo.validar_email("email"))
from mimodulo import holaMundo # para importar una funcion en especifico
print(holaMundo("Juan perez"))

# modulo fecha
import datetime
print(datetime.date.today())

fecha_completa = datetime.datetime.now()
print(fecha_completa)

print(fecha_completa.year)
print(fecha_completa.month)
print(fecha_completa.day)
print(fecha_completa.hour)
print(fecha_completa.minute)
print(fecha_completa.second)

fecha_personalizada = fecha_completa.strftime("%d/%m/%Y , %H: %M:%S")
print("mi fecha peronaizadan es :", fecha_personalizada)

print(datetime.datetime.now().timestamp())
"""
# modulo de matematicas
import math
print("raix cuadrada de 10 : ", math.sqrt(10))

print ("numero pi : ", math.pi)

print("numero redondeado de 5.89 : ", round(5.89))
print("numero redondeado :", math.floor(6.8445))

# modulo random
import random
print("numero aleatorio entre 15 y 67 :", random.randint(15,67))