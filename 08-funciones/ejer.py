# ejercicios de funciones 4.1

# EJERCICIO 1 
print("******* VALIDACION DE EMAIL ********")

def validar_email(email):
    if "@" in email:
        return True
    else:
        return False

email = input("Ingresa tu direccion de email: ")

# para llamar la funcion y obtener el resultado
resultado = validar_email(email)

# se muestra el resultado de la validacion
if resultado == True:
    print("La direccion de correo es valida")

else:
    print("La direccion de correo no es valida., por favor ingresa una direccion valida")

print("******* FIN DEL EJERCICIO ********")


# EJERCICIO 2 
print("******* INICIO EJERCICIO 2 ********")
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

print("******* EJERCICIO 2 FINALIZADO ********")

# EJERCICIO 3
print("******* EJERCICIO 3 INICIO********")
def sumar_digitos(numero):
    suma = 0
    numero = abs(numero)
    while numero > 0:
        digito = numero % 10
        suma = suma + digito
        numero = numero // 10
    return suma

# Acumuladores
suma_numeros = 0
suma_digitos_total = 0

numero = int(input("Ingresa un numero (0 para terminar): "))

while numero != 0:

    # Acumular los numeros completos
    suma_numeros += numero

    # Calcular la suma de los digitos
    resultado = sumar_digitos(numero)

    # Acumular la suma de los digitos
    suma_digitos_total += resultado

    print(f"La suma de los digitos de {numero} es: {resultado}")
    print("-------------------------------")

    # Solicitar otro numero
    numero = int(input("Ingresa otro numero (0 para terminar): "))
print("******* RESULTADOS ********")
print("La suma de todos los numeros es:", suma_numeros)
print("La suma total de sus digitos es:", suma_digitos_total)
print("******* EJERCICIO 3 FINALIZADO ********")

# EJERCICIO 4
print("******* EJERCICIO 4 INICIO********")
def es_primo(numero):
    if numero < 2:
        return False
    for divisor in range(2, numero):
        if numero % divisor == 0:
            return False
    return True

numero = int(input("Ingresa un numero entero: "))

resultado = es_primo(numero)

if resultado:
    print("El numero", numero, "es primo")
else:
    print("El numero", numero, "no es primo")
print("******* EJERCICIO 4 FINALIZADO ********")

# EJERCICIO 5
print("******* EJERCICIO 5 INICIO ********")
def frecuencia_digito(numero, digito):
    contador = 0
    numero = abs(numero)
    while numero > 0:
        ultimo_digito = numero % 10
        if ultimo_digito == digito:
            contador = contador + 1
        numero = numero // 10
    return contador

numero = int(input("Ingresa un numero entero: "))
digito = int(input("Ingresa el digito que deseas buscar (0-9): "))
# Validar que sea un digito
while digito < 0 or digito > 9:
    print("Error: debes ingresar un digito entre 0 y 9")
    digito = int(input("Ingresa nuevamente el digito: "))
# Llamar a la funcion
resultado = frecuencia_digito(numero, digito)
# Mostrar resultado
print("El digito", digito, "aparece", resultado, "veces en el numero", numero)
print("******* EJERCICIO 5 FINALIZADO ********")

# EJERCICIO 6
print("******* EJERCICIO 6 INICIO ********")
def calcular_factorial(numero):

    factorial = 1
    for i in range(1, numero + 1):
        factorial = factorial * i
    return factorial
contador = 0

numero = int(input("Ingresa un numero ( -1 para terminar): "))

while numero != -1:
    if numero < 0:
        print("Error: ingresa un numero positivo o cero.")
    else:
        resultado = calcular_factorial(numero)
        print("El factorial de", numero, "es:", resultado)
        contador = contador + 1
    print("-------------------------------")
    numero = int(input("Ingresa otro numero (-1 para terminar): "))
print("Cantidad de numeros leidos:", contador)
print("******* EJERCICIO 6 FINALIZADO ********")

# ejercicio 7 
print("******* EJERCICIO 7 INICIO ********")
def sumar_digitos(numero):
    suma = 0
    while numero > 0:
        digito = numero % 10
        suma = suma + digito
        numero = numero // 10
    return suma
# Inicializar variables para el seguimiento de resultados
mayor_suma = -1
numero_mayor = 0
contador_menores_10 = 0
cantidad_numeros = 0

# Solicitar el primer numero
numero = int(input("Ingresa un numero positivo (0 para terminar): "))

# Ciclo principal
while numero != 0:
    if numero < 0:
        print("Error: debes ingresar un numero positivo.")
    else:
        # Calcular la suma de los digitos
        suma = sumar_digitos(numero)
        print("La suma de los digitos de", numero, "es:", suma)
        # Comprobar si es la mayor suma encontrada
        if suma > mayor_suma:
            mayor_suma = suma
            numero_mayor = numero
        # Contar sumas menores que 10
        if suma < 10:
            contador_menores_10 += 1
        # Contar numeros positivos procesados
        cantidad_numeros += 1
    print("-------------------------------")
    numero = int(input("Ingresa otro numero positivo (0 para terminar): "))
# Mostrar resultados
if cantidad_numeros > 0:
    print("El numero con mayor suma de digitos es:", numero_mayor)
    print("Su suma de digitos es:", mayor_suma)
    print("Cantidad de numeros con suma menor que 10:", contador_menores_10)
else:
    print("No se ingresaron numeros positivos.")

print("******* EJERCICIO 7 FINALIZADO ********")

#EJERCICIO 8
print("******* EJERCICIO 8 INICIO ********")
# FUNCION DEL EJERCICIO 4: Verificar si es primo
def es_primo(numero):
    if numero < 2:
        return False
    for divisor in range(2, numero):
        if numero % divisor == 0:
            return False
    return True
# FUNCION DEL EJERCICIO 2: Sumar los digitos
def sumar_digitos(numero):
    suma = 0
    while numero > 0:
        digito = numero % 10
        suma = suma + digito
        numero = numero // 10
    return suma
# FUNCION DEL EJERCICIO 5: Contar la frecuencia de un digito
def frecuencia_digito(numero, digito):
    contador = 0
    while numero > 0:
        ultimo_digito = numero % 10
        if ultimo_digito == digito:
            contador = contador + 1
        numero = numero // 10
    return contador
# FUNCION DEL EJERCICIO 6: Calcular factorial
def calcular_factorial(numero):
    factorial = 1
    for i in range(1, numero + 1):
        factorial = factorial * i
    return factorial

numero_mayor = None
numero = int(input("Ingresa un numero primo (uno no primo para terminar): "))
while es_primo(numero):
    # Sumar los digitos
    suma = sumar_digitos(numero)
    print("La suma de los digitos es:", suma)
    # Solicitar un digito
    digito = int(input("Ingresa un digito entre 0 y 9: "))
    while digito < 0 or digito > 9:
        print("Error: debes ingresar un digito entre 0 y 9.")
        digito = int(input("Ingresa otro digito: "))
    # Contar frecuencia
    frecuencia = frecuencia_digito(numero, digito)
    print("El digito", digito, "aparece", frecuencia, "veces.")
    # Buscar el numero mayor
    if numero_mayor is None or numero > numero_mayor:
        numero_mayor = numero
    print("-------------------------------")
    numero = int(input("Ingresa otro numero primo (uno no primo para terminar): "))
# RESULTADO FINAL
print("******* RESULTADOS FINALES ********")
if numero_mayor is not None:
    print("El mayor numero primo ingresado fue:", numero_mayor)
    resultado = calcular_factorial(numero_mayor)
    print("El factorial es:", resultado)
else:
    print("No se ingresaron numeros primos.")
print("******* EJERCICIO 8 FINALIZADO ********")

# ejercicio 9
print("******* EJERCICIO 9 INICIO ********")
def coordenadaZ(x, y):
    x = x + 10
    y = y + 15
    return x + y

x = int(input("Ingrese coordenada x: "))
y = int(input("Ingrese coordenada y: "))

for i in range(3):
    z = coordenadaZ(x, y)
    x = x + 1
    y = y + 1

print(x, " . ", y)
print("******* EJERCICIO 9 FINALIZADO ********")
# el resultado de x = 6  and y = 7 es = 9 . 10

print("******* EJERCICIO 10 INICIO ********")

# ejercicio 10
def maximo(a, b):
    if a > b:
        return a
    else:
        return b
def minimo(a, b):
    if a < b:
        return a
    else:
        return b
x = 5
y = 1

print(maximo(x - 3, minimo(x + 2, y - 5)))
print("******* EJERCICIO 10 FINALIZADO ********")

# ejercicio 11
print("******* VALIDAR DNI inicio de ejer 11 ********")
def validar_dni(dni):
    cantidad = len(str(dni))

    if 7 <= cantidad <= 8:
        return True
    else:
        return False
dni = int(input("Ingresa tu numero de DNI: "))
if validar_dni(dni):
    print("El DNI es valido.")
else:
    print("El DNI no es valido.")
print("******* ejercicio 11 terminado ********")

#EJERCICIO 12
print("******* ejer 12 inicio -LONGITUD DE LA ULTIMA PALABRA ********")
def longitud_ultima_palabra(texto):
    palabras = texto.split()
    if len(palabras) == 0:
        return 0
    ultima_palabra = palabras[-1]
    return len(ultima_palabra)
texto = input("Ingresa una frase: ")
resultado = longitud_ultima_palabra(texto)
print("La longitud de la ultima palabra es:", resultado)
print("******* ejercicio 12 finalizado ********")

# ejercicio 13
print("******* ejercicio 13 inicio - REGISTRO DE SOCIOS ********")
nombre_completo = input("Ingresa el nombre completo (Enter para terminar): ")
while nombre_completo != "":

    # Separar el nombre completo
    partes = nombre_completo.split()

    # Obtener primer nombre y apellido
    primer_nombre = partes[0]
    apellido = partes[-1]

    # Solicitar DNI
    dni = input("Ingresa el numero de DNI: ")

    # Validar que tenga 7 u 8 digitos
    while not (dni.isdigit() and len(dni) in (7, 8)):
        print("DNI incorrecto. Debe tener 7 u 8 digitos.")
        dni = input("Ingresa nuevamente el DNI: ")

    # Contar las letras del apellido
    cantidad_letras = len(apellido)

    # Obtener los primeros tres digitos
    primeros_digitos = dni[0:3]

    # Crear identificador
    identificador = primer_nombre + str(cantidad_letras) + primeros_digitos

    # Mostrar resultado
    print("-------------------------------")
    print("Nombre:", nombre_completo)
    print("DNI:", dni)
    print("Identificador:", identificador)
    print("-------------------------------")
    # Solicitar otro socio
    nombre_completo = input("Ingresa otro nombre completo (Enter para terminar): ")

print("******* ejercicio 13 finalizado ********")


# EJERCICIO 14
print("******* ejercicio 14 inicio - TITULO ********")
def titulo(texto):
    """
    Convierte la primera letra de cada palabra en mayuscula
    y las demas letras en minuscula.

    >>> titulo("hola mundo")
    'Hola Mundo'
    >>> titulo("PYTHON ES GENIAL")
    'Python Es Genial'
    >>> titulo("bUeNaS tArDeS")
    'Buenas Tardes'
    >>> titulo("hola  mundo")
    'Hola  Mundo'
    >>> titulo("   hola mundo   ")
    '   Hola Mundo   '
    >>> titulo("")
    ''
    >>> titulo("123 hola!")
    '123 Hola!'
    >>> titulo("¿HOLA, MUNDO!")
    '¿Hola, Mundo!'
    """

    palabras = texto.split(" ")
    resultado = []

    for palabra in palabras:
        nueva_palabra = ""
        primera_letra = True

        for caracter in palabra:
            if caracter.isalpha():
                if primera_letra:
                    nueva_palabra = nueva_palabra + caracter.upper()
                    primera_letra = False
                else:
                    nueva_palabra = nueva_palabra + caracter.lower()
            else:
                nueva_palabra = nueva_palabra + caracter

        resultado.append(nueva_palabra)

    return " ".join(resultado)


# PROGRAMA PRINCIPAL
if __name__ == "__main__":

    texto = input("Ingresa un texto: ")
    resultado = titulo(texto)

    print("Texto transformado:", resultado)

    # Ejecutar pruebas automaticas
    import doctest
    doctest.testmod(verbose=True)
    
print("******* ejercicio 14 finalizado ********")


