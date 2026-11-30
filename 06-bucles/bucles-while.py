"""
#BUCLE WHILE
estructura de control que itera o repite la ejecución de una
serie de instrucciones tantas veces como sea necesario, hasta
que deje de cumplirse la condición.

contador = 1
while condición:
    bloque de instrucciones
    actualización de contador
"""

contador = 1
while contador <= 100:
    print(f"Estoy en el numero: {contador}")
    contador += 1


#Variacion colocando una coma
print("--------------------------------------------------")
contador = 1
muestrame = str(0)

while contador <= 100:
    muestrame = muestrame + ", " + str(contador)
    contador += 1
    print(muestrame)

#Ejemplo de tabla de multiplicar con el While.


print("### EJEMPLO ###")

numero_usuario = int(input("¿De que numero quieres la tabla?: ")) #creacion de variable con parseo int
if numero_usuario < 1: #Comprobar si numero de usuario es menor a 1
    numero_usuario = 1 #Le damos un valor de usuario que sera 1
print(f"### Tabla del {numero_usuario} ###") #se muestra la tabla de multiplicar
contador = 1 #se define el contador
while contador <= 10: # mientras que el contador sea menor o igual a 10 sigue entrando en el bucle
    print(f"{numero_usuario} X {contador} = {numero_usuario*contador}") #y muestra la multiplicación
    contador += 1 #Actualizamos el contador para uno de factores
else: # si no
    print("Tabla terminada.") #Termina