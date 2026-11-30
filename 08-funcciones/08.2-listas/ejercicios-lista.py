# =====================================================================
# EJERCICIO 1: Almacenar asignaturas y mostrarlas
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 1: Mostrar lista de asignaturas")
print("="*60)

asignaturas = ["Filosofía", "Matemáticas", "Física", "Química", "Historia", "Español"]
print(asignaturas)


# =====================================================================
# EJERCICIO 2: Mostrar mensaje "Yo estudio <asignatura>"
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 2: Mensaje personalizado por asignatura")
print("="*60)

asignaturas = ["Filosofía", "Matemáticas", "Física", "Química", "Historia", "Lengua"]
for asignatura in asignaturas:
    print(f"Yo estudio {asignatura}")


# =====================================================================
# EJERCICIO 3: Pedir notas y mostrarlas después
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 3: Pedir notas y mostrar resultados")
print("="*60)

asignaturas = ["Filosofía", "Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = []

# Pedimos las notas y las guardamos en la lista 'notas'
for asignatura in asignaturas:
    nota = input(f"¿Qué nota has sacado en {asignatura}? ")
    notas.append(nota)

print("\n--- Resultados ---")
# Recorremos ambas listas al mismo tiempo usando los índices
for i in range(len(asignaturas)):
    print(f"En {asignaturas[i]} has sacado {notas[i]}")


# =====================================================================
# EJERCICIO 4: Números del 1 al 10 en orden inverso separados por comas
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 4: Números del 1 al 10 invertidos")
print("="*60)

# Creamos la lista del 1 al 10
numeros = list(range(1, 11))

# Invertimos el orden de la lista
numeros.reverse()

# El asterisco (*) desempaqueta la lista y sep=", " los separa por comas
print(*numeros, sep=", ")


# =====================================================================
# EJERCICIO 5: Abecedario eliminando posiciones múltiplos de 3
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 5: Abecedario sin posiciones múltiplos de 3")
print("="*60)

# Creamos la lista del abecedario (26 letras)
abecedario = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
              'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# Usamos una lista de comprensión con enumerate.
# Sumamos 1 al índice (i + 1) porque en Python los índices empiezan en 0, 
# pero queremos contar las posiciones humanas (1, 2, 3...).
# Si la posición NO es múltiplo de 3, la letra se queda.
abecedario_filtrado = [letra for i, letra in enumerate(abecedario) if (i + 1) % 3 != 0]

print("Abecedario original:")
print(abecedario)
print("\nAbecedario filtrado:")
print(abecedario_filtrado)


# =====================================================================
# EJERCICIO 6: Contar cuántas veces aparece cada vocal en una palabra
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 6: Contador de vocales")
print("="*60)

# Pedimos la palabra y la pasamos a minúsculas para que no importen las mayúsculas
palabra = input("Ingresa una palabra: ").lower()

vocales = "aeiou"

for vocal in vocales:
    # El método .count() cuenta cuántas veces aparece un caracter en un string
    cantidad = palabra.count(vocal)
    print(f"La vocal '{vocal}' aparece {cantidad} veces.")
    