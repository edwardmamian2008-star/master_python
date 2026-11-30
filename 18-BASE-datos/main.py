
import mysql.connector

# conexion Base de datos
database = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
    database="master_python"
)

# la conexion ha sido correcta ?
#print(database)
# cursor que nos permite ejecutar consultas
cursor = database.cursor(buffered=True)
#crear base de datos
"""
cursor.execute("CREATE DATABASE IF NOT EXISTS master_python")
# muestra la base de datos 
cursor.execute("SHOW DATABASES")

for bd in cursor:
    print(bd)
"""
# crear las tablas
cursor.execute("""
CREATE TABLE IF NOT EXISTS vehiculos(
    id INT(10) AUTO_INCREMENT NOT NULL,
    marca VARCHAR(40) NOT NULL,
    modelo VARCHAR(40) NOT NULL,
    precio FLOAT(10,2) NOT NULL,
    CONSTRAINT pk_vehiculo PRIMARY KEY(id)
)
""")

# show tables in base de datos
"""
cursor.execute("SHOW TABLES")
for table in cursor:
    print(table)
"""

# insert registros en la tabla
#cursor.execute("INSERT INTO vehiculos VALUES(null, 'opel', 'Astra', 183000)") 
database.commit() 


carros = [
    ('seat', 'Ibiza', 5000 ),
    ('renaul', 'Clio', 45000),
    ('ciclon', 'saxo', 2396),
    ('mercedes', 'clase c', 20000),
] 

#cursor.executemany("INSERT INTO vehiculos VALUES(null,%s , %s, %s)", carros)
database.commit()


cursor.execute("SELECT * FROM vehiculos ")

resultado = cursor.fetchall()
print("-----------todos los carros--------------")
for vehiculo in resultado:
    print(vehiculo)
print("-----------sentencia sql 2--------------")
cursor.execute("SELECT * FROM vehiculos")
carro = cursor.fetchall()
print(carro)  

cursor.execute("DELETE FROM vehiculos WHERE marca = 'opel' ")
database.commit() 

print("-----------borrados--------------")
print(cursor.rowcount, "borrados!")
print("-----------para actualizar--------------")
cursor.execute("UPDATE vehiculos SET modelo = 'Tigre' WHERE marca = 'renaul'")
database.commit()