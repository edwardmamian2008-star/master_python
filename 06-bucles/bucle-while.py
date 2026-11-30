"""
#BUCLE WHILE
estructura de control que itera o repite la ejecucion de una 
serie de instrucciones tantas veces como sea necesario, hasta
que deje de cumplirse la condicion.

contador 
while condicion:
    bloque de instrucciones
    incremento o decremento del contador
"""
contador = 1
while contador <= 100:
    print(f"estoy en el numero {contador}")
    contador += 1

print("---------------------------------------------------")
contador = 1
muestrame = str(0)
while contador <= 100:
    muestrame = muestrame + ", " + str(contador)

    contador += 1
    print(muestrame)


#ejemplo
print("### EJEMPLO ###")

numero_usuario = int(input("¿de que numero quieres la tabla?: ")) #creacion de variables con parseo int
if numero_usuario < 1: #comprobar si numero de usuarios es menor a 1
    numero_usuario = 1 # le damos un valor de usuarios que sera 1
print(f"### tabla del {numero_usuario}###") #se muestra la tabla de multiplicar
contador = 1 #se define el contador 
while contador <= 10: # mientras que el contador sea menor o igual a 10 sigue entrenando el bucle
    print(f"{numero_usuario} x {contador} = {numero_usuario*contador}") #y muestra la multiplicaciones 
    contador += 1 #actualizamos el contador para uno de factores
else: #si no
    print("tabla terminada.")#termina