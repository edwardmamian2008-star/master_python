"""
listas o arrays son colecciones o conjuntos de datos/valores, bajo 
un unico nombre.
para acceder a esos valores podemos usar un indice numerico.

"""
# definir una lista
#peliculas= [
    #"batman",
   # "spiderman",
  #  "ironman"
#]

#print(peliculas[2])
"""
# inmodificable
cantantes = list(("shakira", "j balvin", "maluma"))
print(cantantes)

year = list(range(2020, 2050))
print(year)

variada = ["Edward", 34, True, "Colombia", 1.73]
print(variada)

# indices
peliculas= [
    "batman",
    "spiderman",
    "ironman"
]
peliculas[1] = "superman"
print(peliculas[1])
print(peliculas[-1]) #ultimo elemento
print(peliculas[0:2]) # desde el indice 0 hasta el 2
print(peliculas[::2]) # desde el indice 0 hasta el final, saltando de 2 en 2

print(peliculas[::-1]) # desde el final hasta el inicio, saltando de 1 en 1
print(peliculas)


# añadir elementos a una lista 
peliculas.append("raz")
print(peliculas)

#recorer una lista

nueva_pelicula = ""
while nueva_pelicula != "parar":
    nueva_pelicula = input("ingresa una pelicula: ")
    peliculas.append(nueva_pelicula)
    if nueva_pelicula != "parar":
        peliculas.append(nueva_pelicula)

print("\n*********LISTA DE PELICULAS***********")
for pelicula in peliculas:
    print(f"{peliculas.index(pelicula)+1}. {pelicula}")
"""
#listas multidimensionales
print("\n*********LISTA DE CONTACTOS***********")
contactos = [
    ["Edward", "edward@outlook.com"],
    ["María", "maria@gmail.com"],
    ["Juan", "juan@yahoo.com"]
]
#print(contactos[1][1]) #acceder al correo de María
for contacto in contactos:
    for elemento in contacto:
        if contacto.index(elemento) == 0:
            print("nombre: " + elemento)
        else:
              print("email:" + elemento)  
    print("\n")
