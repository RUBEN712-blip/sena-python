"""
Diccionario es un tipo que almacena un conjunto de datos.
en formato clave > valor
Es parecido a un array asociativo o un objeto json.
"""

persona = {
    "nombre": "Carlos",
    "apellidos": "Sanchez",
    "email": "carlosanchez@gmail.com"
}
print(persona)
print(persona["email"])

#Lista con Diccionarios
contactos = [
    {
        "nombre": "Carlos",
        "apellidos": "Sanchez",
        "email": "carlossanchez@gmail.com"
    },
    {
        "nombre": "Juan",
        "apellidos": "Perez",
        "email": "juanperez@gmail.com"
    },
    {
        "nombre": "Pedro",
        "apellidos": "Gomez",
        "email": "pedrogomez@gmail.com"
    }
]

print(contactos)
print(contactos[0]['nombre'])
contactos[0]['nombre'] = "Sandra"
print(contactos)
print(contactos[0]['nombre'])

print("\nListado de contactos: ")
for contacto in contactos:
    print("-----------------------")
    print(f"Nombre del contacto: {contacto['nombre']}")
    print(f"Email del contacto: {contacto['email']}")
    print("-----------------------")
    