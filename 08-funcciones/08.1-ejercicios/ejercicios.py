#ejercicio 1 Volver dinámica la edad
def mostrarTuNombre(nombre, edad): #parametro
    print(f"Tu nombre es: {nombre}")
    if edad >= 18:
        print("Y eres mayor de edad")

# Pedimos el nombre
nombre = input("Introduce tu nombre: ")

# Pedimos la edad y la convertimos a entero con int()
edad = int(input("Introduce tu edad: "))

# Llamamos a la función pasando ambas variables dinámicas
mostrarTuNombre(nombre, edad)

#ejercicio 2 optimizar el código para que se pida el numero de la tabla de forma dinámica.
def tabla(numero):
    print(f"Tabla de multiplicar del numero: {numero}")
    
    for contador in range(5):
        operacion = numero * contador
        print(f"{numero} X {contador} = {operacion}")
        
    print("\n") #salto de linea

#  parte en la que el usuario debe escribir
numero_usuario = int(input("¿De qué número quieres la tabla de multiplicar?: "))
tabla(numero_usuario)

# ejercicio 3 para que la calculadora sea dinámica.

def calculadora(numero1, numero2, basicas = False):
    suma = numero1 + numero2
    resta = numero1 - numero2
    multiplicacion = numero1 * numero2
    division = numero1 / numero2
    
    cadena = ""
    
    if basicas != False:
        cadena += "Suma: " + str(suma) + "\n"
        cadena += "Resta: " + str(resta) + "\n"
    else:
        cadena += "Multiplicación: " + str(multiplicacion) + "\n"
        cadena += "División: " + str(division) + "\n"
        
    return cadena

#  usuario debe escrribir 
print("\n--- CALCULADORA DINÁMICA ---")

# 1. Pedimos los números float por si pide desimales
num1 = float(input("Ingresa el primer número: "))
num2 = float(input("Ingresa el segundo número: "))

respuesta = input("¿Quieres operaciones básicas (Suma/Resta)? Escribe 's' o 'n': ").lower()

# 3. Convertimos la respuesta de texto a un valor 
if respuesta == 's':
    es_basica = True
else:
    es_basica = False

# 4. Llamamos a la función con los datos del usuario e imprimimos el resultado
print("\nResultado:")
print(calculadora(num1, num2, es_basica))
