from io import open 
import pathlib
import shutil
# abrir archivo
ruta = str(pathlib.Path().absolute()) + "/fichero_texto.txt"
archivo = open(ruta, "a+") # r = read, w = write, a = append, r+ = read and write

# escribir archivo 
archivo.write("*** soy un texto metido desde python****\n")

#cerrar archivo 
archivo.close()

ruta = str(pathlib.Path().absolute()) + "/fichero_texto.txt"
archivo_lectura = open(ruta, "r") # r = read, w = write, a = append, r+ = read and write

# leer contenido

#contenido = archivo_lectura.read()
#print(contenido)

# leer contenido y guardarlo en una lista
lista = archivo_lectura.readlines()
archivo_lectura.close()
print(lista)

for frase in lista:
    print("-> " + frase.upper())
"""
# copiar acchivo  
ruta_original = str(pathlib.Path().absolute()) + "/fichero_texto.txt"
ruta_nueva = str(pathlib.Path().absolute()) + "/fichero_texto_copiado.txt" 
shutil.copyfile(ruta_original, ruta_nueva)

# mover archivo
ruta_original = str(pathlib.Path().absolute()) + "/fichero_texto_copiado.txt"
ruta_nueva = str(pathlib.Path().absolute()) + "/fichero_nuevo.txt"
shutil.move(ruta_original, ruta_nueva)
"""
# eliminar archivo
import os
ruta_nueva = str(pathlib.Path().absolute()) + "/fichero_nuevo.txt"
os.remove(ruta_nueva)







