
# Importamos datetime para trabajar con fechas y horas
import datetime

# Importamos hashlib para realizar operaciones de hash (resumen criptográfico)
import hashlib

# Importamos el módulo conex.py que contiene la conexión a MySQL
import usuarios.conex as conex

# Llamamos a la función connectar() que está dentro del módulo conex
# Esta función nos devuelve los elementos necesarios para trabajar con MySQL
connect = conex.connectar()

# Guardamos la conexión con la base de datos en la variable database
database = connect[0]

# Guardamos el cursor en la variable cursor
# El cursor nos permitirá ejecutar consultas SQL
cursor = connect[1]


#print(database) para saber si quedo conectada la bd


# Creamos la clase Usuario
# Esta clase representa a los usuarios que se registran en el sistema
class Usuario:

    # Constructor de la clase
    # Se ejecuta automáticamente cuando creamos un objeto Usuario
    def __init__(self, nombre, apellidos, email, password):

        # Guardamos el nombre recibido en el atributo nombre
        self.nombre = nombre

        # Guardamos los apellidos recibidos
        self.apellidos = apellidos

        # Guardamos el correo electrónico
        self.email = email

        # Guardamos la contraseña
        self.password = password

    # Método encargado de registrar un usuario en MySQL
    def registrar(self):

        # Obtenemos la fecha y hora actual del sistema
        fecha = datetime.datetime.now()

        #para cifrar la clave

        # Creamos un objeto de hash utilizando el algoritmo SHA-256
        cifrado = hashlib.sha256()

        # Convertimos la contraseña en bytes utilizando UTF-8
        # y la enviamos al objeto de hash para procesarla
        cifrado.update(self.password.encode('utf8'))

        # Creamos la consulta SQL para insertar un nuevo usuario
        # null permite que MySQL genere automáticamente el identificador
        # Cada %s representa un valor que enviaremos a la consulta
        sql = "INSERT INTO usuarios VALUES(null, %s, %s, %s, %s, %s)"

        # Creamos una tupla con los datos que vamos a guardar
        # En lugar de guardar la contraseña original, guardamos su hash
        # El orden debe coincidir con los %s de la consulta SQL
        usuario = (self.nombre, self.apellidos, self.email, cifrado.hexdigest(), fecha)

        # Intentamos ejecutar el registro en la base de datos
        try:

            # Ejecutamos la consulta SQL enviando los datos de la tupla
            cursor.execute(sql, usuario)

            # Confirmamos los cambios para que queden guardados en MySQL
            database.commit()

            # Creamos una lista con dos elementos:
            # posición 0: cantidad de filas afectadas
            # posición 1: el objeto Usuario actual (self)
            result = [cursor.rowcount, self]

        # Si ocurre algún error durante el registro
        except Exception as e:

            # Mostramos el mensaje del error que ocurrió
            print("Error al registrar usuario:", e)

            # Indicamos que el registro no fue exitoso
            # y conservamos el objeto Usuario
            result = [0, self]

        # Devolvemos el resultado al archivo acciones.py
        return result

    # Método encargado de identificar al usuario
    def identificar(self):
        sql = "SELECT * FROM usuarios WHERE email = %s AND password = %s"
         #para cifrar la clave
        
                # Creamos un objeto de hash utilizando el algoritmo SHA-256
        cifrado = hashlib.sha256()
        
                # Convertimos la contraseña en bytes utilizando UTF-8
                # y la enviamos al objeto de hash para procesarla
        cifrado.update(self.password.encode('utf8'))
        # datos para la consulta
        usuario = (self.email, cifrado.hexdigest())

        cursor.execute(sql , usuario)
        result = cursor.fetchone()
        return result

        


    