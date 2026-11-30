"""
Proyecto python y MySql por consola
- Abrir un asisente 
- Login o registro
-Si elegimos logn, identficar al usuaio y nos pregunta
-Crear nota
"""
from usuarios import acciones

print("""
Acciones disponibles:
    - registro
    - login
""")

hazel = acciones.Acciones()

accion = input("¿Que quiere hacer?: ")



if accion == "registro":
    hazel.registro()
    
elif accion == "login":
    hazel.login()