# Iportar modulo 

import sqlite3

#conexion a base de datos

conexion = sqlite3.connect('pruebas.db')
#crear cursor 
cursor = conexion.cursor()

# Crear tabla
cursor.execute("""
CREATE TABLE IF NOT EXISTS productos(
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     titulo VARCHAR(255),
     descripcion TEXT,
     precio INTEGER
);
""")
conexion.commit()

#Guardar los cambios
conexion.commit()

"""
#Insertar datos
cursor.execute("INSERT INTO productos Values(null, 'Prmer producto', 'Descripcion de mi producto', 500)")
conexion.commit()
"""
# Borrar registros 
#cursor.execute("DELETE FROM productos")
#conexion.commit()

# Insertar muchos registros a la vez
productos = [
    ("Tablet", "10 pulgadas", 500000),
    ("Portátil", "15 pulgadas", 700000),
    ("Teléfono móvil", "Iphone", 1400000),
    ("Procesador", "Core7", 800000),
]
cursor.executemany("INSERT INTO productos VALUES (null, ?, ?, ?)", productos)
conexion.commit()

# Actualizar registro
cursor.execute("UPDATE productos SET precio = 600000 WHERE precio = 500000")
conexion.commit()



# Listar datos
cursor.execute("SELECT * FROM productos WHERE precio <=1000000;")
productos = cursor.fetchall()

for producto in productos:
    print ("ID: ", producto[0])
    print ("Titulo: ", producto[1])
    print ("Descripcion: ", producto[2])
    print ("Presio: ", producto[3])
    print("\n")



# Cerrar la conexion 
conexion.close()
