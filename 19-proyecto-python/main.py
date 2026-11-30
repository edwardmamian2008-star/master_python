
"""
proyecto python en Mysql por consola
-abrir asistente
-login registro
-si elegimos registro, creara un usuario en bd
-si elegimos login , identificara al usuario y nos pregunta

"""

# Importamos el archivo acciones.py que está dentro de la carpeta usuarios
from usuarios import acciones

# Mostramos las opciones disponibles para el usuario
print("""
Acciones disponibles:
    -registro
    -login
""")

# Creamos un objeto llamado hazel de la clase Acciones
# Esto nos permite acceder a los métodos de dicha clase
hazel = acciones.Acciones()

# Solicitamos al usuario que escriba qué acción desea realizar
accion = input("¿Qué quiere hacer?: ")

# Comprobamos si el usuario escribió la palabra registro
if accion == "registro":

    # Si se cumple la condición, ejecutamos el método registro()
    # Este método se encuentra dentro de la clase Acciones
    hazel.registro()

# Si no se cumple la primera condición, comprobamos si escribió login
elif accion == "login":

    # Si escribió login, ejecutamos el método login()
    hazel.login()

# Si no escribió ninguna de las opciones anteriores
else:

    # Mostramos un mensaje indicando que la acción no es válida
    print("Acción no válida, ingresa de nuevo")

