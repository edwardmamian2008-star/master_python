"""
def sumar(a, b):
    x = a + b
    print (("Resultado suma : "), (x))

print("------------------------------------------------")

def sumar(a, b):
    x = a + b
    print (("Resultado suma : "), (x))
sumar(2,3)

def restar(b , c):
    x = b - c
    print(("resultado resta : "), (x))

print("------------------------------------------------")
def restar(b , c):
    x = b-c
    print(("resultado resta : "), (x))
restar(9,6)    



# practicando for me 

print("******* EJERCICIO COMPLETO ********")

name = input("Ingresa tu name: ")
print(f"Bienvenido {name} a tu repositorio")

print("-----------SIGUIENTE-------------")

lastname = input("Ingresa tu last name: ")

print("-----------CONFIRMACION DE LAST NAME-------------")
print(f"Usuario {name}, confirmas tu last name {lastname}")

edad = int(input("Ingresa tu edad please: "))

print(f"Tu edad es {edad}, usuario {name}, revisando ...")

if edad < 1 or edad > 100:
    print("Edad no valida")

elif edad > 18:
    print("Edad apropiada, puedes seguir mr")

elif edad == 18:
    print(f"Tienes 18 recien cumplidos, felicidades {name}")

else:
    print("Eres menor de edad, no puedes avanzar")


print("------ SIGUIENTE ---------")

pais = input("Ingresa un pais: ").lower().strip()

if pais == "colombia":
    print("Eres paisano")

elif pais == "venezuela":
    print("Eres un chamo")

else:
    print("Pais no existente en la lista, intenta con otro")


print("------ OPERACIONES MATEMATICAS ---------")

num1 = int(input("Ingresa el primer numero: "))
num2 = int(input("Ingresa tu segundo numero: "))

# Operaciones
restaa = num1 - num2
sumaa = num1 + num2
multi = num1 * num2
resi = num1 % num2 if num2 != 0 else None

print(f"\nTus resultados con {num1} y {num2} son:")

print(f"Resta: {restaa}")
print(f"Suma: {sumaa}")
print(f"Multiplicacion: {multi}")

if num2 != 0:
    divi = num1 / num2
    print(f"Division: {divi}")
    print(f"Residuo: {resi}")
else:
    print("Division: No se puede dividir entre cero")
    print("Residuo: No se puede calcular el modulo entre cero")

print("------ FIN DEL EJERCICIO ---------")


# EJERCICIO 1: LISTA DE ASIGNATURAS


print("\n******* EJERCICIO 1 ********")

asignaturas = ["Filosofia","Matematicas","Fisica","Quimica","Historia","Español"]

print("Las asignaturas del curso son:")
print(asignaturas)



# EJERCICIO 2: MENSAJE POR ASIGNATURA

print("\n******* EJERCICIO 2 ********")

asignaturas = [
    "Filosofia",
    "Matematicas",
    "Fisica",
    "Quimica",
    "Historia",
    "Lengua"
]

for asignatura in asignaturas:
    print(f"Yo estudio {asignatura}")


print("\n******* EJERCICIO 3 ********")

asignaturas = [
    "Filosofia",
    "Matematicas",
    "Fisica",
    "Quimica",
    "Historia",
    "Lengua"
]

notas = []

for asignatura in asignaturas:

    nota = float(input(f"Que nota sacaste en {asignatura}: "))

    notas.append(nota)

print("\n******* RESULTADOS ********")

for asignatura, nota in zip(asignaturas, notas):
    print(f"En {asignatura} has sacado {nota}")


print("\n******* EJERCICIO 4 ********")

numeros = list(range(1, 11))

numeros.reverse()

print("Numeros en orden inverso:")
print(", ".join(map(str, numeros)))


print("\n******* EJERCICIO 5 ********")

abecedario = list("abcdefghijklmnñopqrstuvwxyz")

print("Abecedario original:")
print(abecedario)

for posicion in range(len(abecedario), 0, -1):

    if posicion % 3 == 0:

        del abecedario[posicion - 1]

print("\nAbecedario despues de eliminar posiciones multiplos de 3:")
print(abecedario)

print("\n***************TALLER FINALIZADO*****************")
"""









def sumar_digitos(numero):
    suma = 0
    while numero > 0:
        digito = numero % 10
        suma = suma + digito
        numero = numero // 10
    return suma

numero = int(input("Ingresa un numero (0 para terminar): "))

while numero != 0:
    resultado = sumar_digitos(abs(numero))
    print(f"La suma de los digitos de {numero} es: {resultado}")
    print("-------------------------------")
    numero = int(input("Ingresa otro numero (0 para terminar): "))


def verificar(edad):
    if edad >= 18 :
        return True
    else :
        return False

edad = int(input("ingresa tu edad please ... "))
resultado = verificar(edad)
if resultado == True:
    print("Eres mayor puedes seguir bro ")
else:
    print("eres menor de edad ., no puedes seguir .")



    

        
    
    




    

        

   



       
