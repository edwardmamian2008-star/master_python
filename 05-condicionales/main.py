"""
#Estructura de control que me permite controlar el flujo del programa
Condicional IF

SI se_cumple_esta_condición:
    Ejecutar grupo de instruccciones
SI NO:
    Se Ejecutan otro grupo de instruccciones

en python

if condicion:
    instrucciones
else:
    otras instrucciones
"""
# ejemplo 1

print("----- EJEMPLO 1 ------")

color = input("adivine cual es mi color favorito: ")
#operador de compaaración ==
if color == "rojo":
    print("correcto")
else:
    print("color incorrecto")

print("----- EJEMPLO 2 ------")

year = int(input("¿En qué año estamos? "))  # variable que me compare el año

if year >= 2020:
    print("Estamos de 2021 en adelante")
else:
    print("Es un año anterior al 2021")


print("******* EJEMPLO 3 ********")

nombre = "Edward Mamian"
ciudad = "popayan"
continente = "america"
edad = 18
mayoria_edad = 18

if edad >= mayoria_edad:
    #isntrucciones

    print(f"{nombre} es mayor de edad")
    if continente != "america":
        print("el usuario no es americano")
    else:
        print(f"es americano y de la ciudad de {ciudad}")
else:
    print(f"{nombre} no es mayor de edad")



print("******* EJEMPLO 4 ********")

dia = int(input("Introduce el numero del dia de la semana del uno al siete: "))

if dia < 1 or dia > 7:
    print("Fuera de los parametros. Ingresa un numero del 1 al 7.")

elif dia == 1:
    print("Es lunes")

elif dia == 2:
    print("Es martes")

elif dia == 3:
    print("Es miercoles")

elif dia == 4:
    print("Es jueves")

elif dia == 5:
    print("Es viernes")

elif dia == 6:
    print("Es sabado")

elif dia == 7:
    print("Es domingo")




print("***** EJEMPLO 5 ******")

edad_minima = 18
edad_maxima = 65
edad_oficial = int(input("¿tienes edad para trabajar? digite su edad!!"))
if edad_oficial >= 18 and edad_oficial <= 65:
    print("estas en edad de trabajar!!")
else:
    print("no estas en edad de trabajar ., te esperamos cuando tengas la mayoria de edad!!")


print("******* EJEMPLO 6 ********")

pais = "alemania"

if pais == "mexico" or pais == "españa" or pais == "colombia":
    print(f"{pais} es un pais de habla hispana")
else:
    print(f"{pais} no es un pais de habla hispana")


pais = input("ingresa un pais please ... ")
if pais == "colombia" or pais == "mexico" or pais == "venezuela":
    print(f"{pais} es un pais hispa")
else:
    print(f"{pais} no es de habla hispana., chao pescao.")

print("******* EJEMPLO 7 ********")

pais = "colombia"

if not(pais == "mexico" or pais == "españa" or pais == "colombia"):
    print(f"{pais} no es un pais de habla hispana")
else:
    print(f"{pais} es un pais de habla hispana")




print("******* EJEMPLO 8 ********")

pais = "españa"
if pais != "mexico" and pais != "españa" and pais != "colombia":
    print(f"{pais} no es un pais de habla hispana")
else:
    print(f"{pais} es un pais de habla hispana")
