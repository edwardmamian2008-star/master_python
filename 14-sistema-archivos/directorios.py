import os

# crear carpeta
if not os.path.isdir("./mi_carpeta"):
    os.mkdir("./mi_carpeta")
else :
    print(" ya existe directorio ")  

# elominar carpeta
os.rmdir("./mi_carpeta")
      