"""
FUNCIONES:
Una funcion es un conjunto de instrucciones agrupadas bajo
un nombre concreto que pueden reutilizarse invocando a
la función cuantas veces como sea necesario. Ejemplo de sintaxis:

def nombreDeMiFuncion(parametros):
    #bloque de codigo / conjunto de instrucciones
#invocar
nombreDeMiFuncion(mi_parametro)
"""

#Ejemplo 1
print("###### Ejemplo 1 ######")
#Definir función
def muestraNombre():
    print("Victor")
    print("Pedro")
    print("Juan")
    print("Felipe")
    print("Santiago")
    print("Sandra")

#invocar función
muestraNombre()


#Ejemplo 2 - Parametros
print(" ###### Ejemplo 2 PARAMETROS #####")

def mostrarTuNombre(nombre): #parametro
    print(f"Tu nombre es: {nombre}")

mostrarTuNombre("Carlos Perez")
mostrarTuNombre("Sandra Flores")
mostrarTuNombre("Juan Garcia")

#Pasar datos por teclado para Funciones

#Ejemplo 2 - Parametros
print(" ###### Ejemplo 2 PARAMETROS #####")

def mostrarTuNombre(nombre): #parametro
    print(f"Tu nombre es: {nombre}")

nombre = input("Introduce tu nombre: ")
mostrarTuNombre(nombre)
def mostrarTuNombre(nombre, edad): #parametro
    print(f"Tu nombre es: {nombre}")
    if edad >= 18:
        print("Y eres mayor de edad")

nombre = input("Introduce tu nombre: ")
mostrarTuNombre(nombre, 19)


#Ejemplo 3 - Parametros
print(" ###### Ejemplo 3 PARAMETROS Tablas de Multiplicar #####")

def tabla(numero):
    print(f"Tabla de multiplicar del numero: {numero}")
    
    for contador in range(5):
        operacion = numero * contador
        print(f"{numero} X {contador} = {operacion}")
        
    print("\n") #salto de linea

tabla(3)
tabla(14)


#Ejemplo 4 - Parametros Opcionales
print(" ###### Ejemplo 4 PARAMETROS Opcionales #####")

def getEmpleado(nombre, dni = None):
    print("EMPLEADO")
    print(f"Nombre: {nombre}")
    if dni !=None:
        print(f"DNI: {dni}")

getEmpleado("Ruben figueroa", 76327191)

#Ejemplo 5 - Parametros Opcionales y return o devolver datos de una función
print(" ##### Ejemplo 5 PARAMETROS Opcionales y return o devolver datos de una función #####")

def calculadora(numero1, numero2, basicas = False):
    suma = numero1 + numero2
    resta = numero1 - numero2
    multiplicacion = numero1 * numero2
    division = numero1 / numero2
    
    cadena = ""
    
    if basicas != False:
        cadena += "Suma: " + str(suma)
        cadena += "\n"
        cadena += "Resta: " + str(resta)
        cadena += "\n"
    else:
        cadena += "Multiplicación: " + str(multiplicacion)
        cadena += "\n"
        cadena += "División: " + str(division)
        cadena += "\n"
        
    return cadena

print(calculadora(10, 5, True))

#Ejemplo 6 - Uso de funciones dentro de una función
print(" ##### Ejemplo 6 Funciones dentro de una función #####")

def getNombre(nombre):
    texto = f"El nombre es: {nombre}"
    return texto

def getApellidos(apellidos):
    texto = f"El apellido es: {apellidos}"
    return texto

def devuelveTodo(nombre, apellidos):
    texto = getNombre(nombre) + "\n" + getApellidos(apellidos)
    return texto

print(devuelveTodo("Jose", "Perez"))

#Ejemplo 7 - Función Lambda
print(" ##### Ejemplo 7 Función Lambda #####")

dime_el_year = lambda year: f"El año es {year}"

print(dime_el_year(2023))