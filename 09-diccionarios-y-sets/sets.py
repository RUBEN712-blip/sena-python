"""
SET es un tipo de dato, para tener una coleccion de valores,
pero no tiene ni indice ni orden
"""

personas = {
    "Carlos",
    "Victor",
    "Juan",
    "Valeria"
}

personas.add("Paco")
print(type(personas))
print(personas)

personas.remove("Victor")
print(personas)