"""
una variable es un contador de informacion de dentro guardara un dato, se pueden crear 
muchas variables y que cada una tenga un dato distinto
"""

#crear variables y asignarles un valor
texto = "SENA formacion en python"
texto2 = "moises garcias python"
numero = "40"
decimales = "7.6"
#mostrar el valor de las variables
print(texto)
print(texto2)
print(numero)
print(decimales)

print("**------------------------------------------------------**")

#sustituir el valor de  algunas  variables /reasignar  valores
numero = "20"
decimales = "13.2"
print(numero)
print(decimales)

#concatenacion
nivel = "TECNOLOGO"
nombre = "ADSO"
centro = "agropecuario"
print(nivel+" - "+nombre+" - "+centro)
print("------------------------------------------------------")
print(f" - {nivel} - {nombre} - {centro}")
print("------------------------------------------------------") 
print("hola soy {} {} y mi centro es {}".format(nivel,nombre,centro))