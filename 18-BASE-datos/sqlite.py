# importar modulo

import sqlite3
# conexion a base de datos

conexion = sqlite3.connect('prueba.db')

# crear cursor
cursor = conexion.cursor()

#crear tabla
cursor.execute("""
CREATE TABLE IF NOT EXISTS productos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo varchar(225), 
        descripcion text, 
        precio int(225) 
)""")

# GUARDAR LOS CAMBIOS
conexion.commit()
"""
# para insert datos
cursor.execute("INSERT INTO productos VALUES(null, 'yuca producto', 'Descripcion del producto', 500)")
conexion.commit()
"""

# borrar registros 
#cursor.execute("DELETE  FROM productos")
#conexion.commit()

# insert muchos a la vez
productos = [
    ( "portatil", "15 pulgadas", "70000"),
    ( "telefono", "ihone", "1200000"),
    ( "televisor", "sanm", "7000000"),
    ( "tablet", "12 pulgadas", "7638000")
]
cursor.executemany("INSERT INTO productos VALUES (null,?,?,?)", productos)
conexion.commit()


#actualizar datos
cursor.execute("UPDATE productos SET precio = 50000001 WHERE precio = 1200000 ")

# para leer los datos (listar datos)
cursor.execute("SELECT * FROM productos")
productos = cursor.fetchall()
for producto in productos:
    print("ID : ", producto[0])
    print("Titulo : ", producto[1])
    print("Descripcion : ",producto[2])
    print("Precio : ", producto[3])
    print("\n")


# cerrar la conexion
conexion.close()