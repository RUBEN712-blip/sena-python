import mysql.connector

# Conexión a la base de datos
database = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
    database = "master_python"
   
)
#¿La conexion ha sido correcta?
#print(database)

#cursor que nos permite ejecutar las consultas
cursor = database.cursor(buffered=True)

#crear base de datos
cursor.execute("CREATE DATABASE IF NOT EXISTS master_python")

for bd in cursor:
    print(bd)

cursor.execute("USE master_python")

# Crear tabla
cursor.execute("""
CREATE TABLE IF NOT EXISTS vehiculos(
    id INT(10) AUTO_INCREMENT NOT NULL,
    marca VARCHAR(40) NOT NULL,
    modelo VARCHAR(40) NOT NULL,
    precio FLOAT(10,2) NOT NULL,
    CONSTRAINT pk_vehiculo PRIMARY KEY(id)
)
""")

#mostrar las bases de datos creadas
cursor.execute("SHOW DATABASES")
for table in cursor:
    print(table)


#Insertar registros e la tabla
#cursor.execute("INSERT INTO vehiculos VALUES(null, 'Opel', 'Astra', 18500)")


# Insertar registros masivos
carros = [
    ('Seat', 'Ibiza', 5000),
    ('Renault', 'Clio', 15000),
    ('Citroen', 'Saxo', 2000),
    ('Mercedes', 'Clase C', 35000)
]
#cursor.executemany("INSERT INTO vehiculos VALUES (null, %s, %s, %s)", carros)
database.commit()


# Listar informacion de la table o de la base de datos
cursor.execute("SELECT * FROM vehiculos")
result = cursor.fetchall()

print("\n--- TODOS MIS CARROS ---")
for carro in result:
    print(carro[1], carro[3])

cursor.execute("SELECT * FRPM vehiculos")
carro = cursor.fetchone()    
print (carro)



# Eliminar
cursor.execute("DELETE FROM vehiculos WHERE marca = 'Mercedes'")
database.commit()
print(cursor.rowcount, "Borrados!!")



# Actualizar
cursor.execute("UPDATE vehiculos SET modelo = 'León' WHERE marca = 'Seat'")
database.commit()
print(cursor.rowcount, "ACUALIZADOS!!")



