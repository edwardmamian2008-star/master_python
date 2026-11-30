"""
#   FOR, estructura interativa que se repite
for variable en elemento_iterable (lista,rango, etc)
    bloque de código
"""
Contador = 0
resultado = 0


for contador in range(0,10):
    print("estoy en el numero "+ str(contador))
    resultado = resultado + contador


print(f"el resultado de la suma es: {resultado}")



#ejemplo tablas de multiplicar
print("******* EJEMPLO 1*******")

numero_usuario = int(input("¿de que numero quieres la tabla? "))

if numero_usuario <= 1:
   numero_usuario = 1

print(f"### tabla de multiplicar del numero {numero_usuario} ###")

for numer_tabla in range(0,10):
    print(f"{numero_usuario} x {numer_tabla} = {numero_usuario * numer_tabla}")
else:
    print(f"tabla {numero_usuario} finalizada")


# ejemplo tablas de multiplicar 
print("******* EJEMPLO 2*******")

numero_usuario = int(input("¿de que numero quieres la tabla? "))

if numero_usuario <= 1:
    numero_usuario = 1

print(f"### tabla de multiplicar del numero {numero_usuario} ###")

for numer_tabla in range(0,10):
    if numero_usuario >= 10:
        print("solo se admiten numero del 1 al 9")
        break
    print(f"{numero_usuario} x {numer_tabla} = {numero_usuario * numer_tabla}")
else:
    print(f"tabla {numero_usuario} finalizada")