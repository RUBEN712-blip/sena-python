# =====================================================================
# EJERCICIO 1: Validar correo electrónico
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 1: Validar correo electrónico")
print("="*60)

def validar_email(email):
    # Retorna True si contiene '@', False si no.
    return "@" in email

email_usuario = input("Ingrese su dirección email: ")
if validar_email(email_usuario):
    print("La dirección es válida.")
else:
    print("La dirección NO es válida.")


# =====================================================================
# EJERCICIO 2: Suma de dígitos hasta ingresar 0
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 2: Suma de dígitos hasta ingresar 0")
print("="*60)

def sumar_digitos(numero):
    # Convierte a string, itera cada caracter y lo suma como entero
    return sum(int(digito) for digito in str(abs(numero)))

while True:
    num = int(input("Ingrese un número (0 para salir): "))
    if num == 0:
        break
    print(f"La suma de los dígitos de {num} es: {sumar_digitos(num)}")


# =====================================================================
# EJERCICIO 3: Suma de dígitos y sumatoria total (Reutilizando función)
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 3: Suma de dígitos y sumatoria total")
print("="*60)

def sumar_digitos(numero):
    return sum(int(digito) for digito in str(abs(numero)))

suma_total_numeros = 0
suma_total_digitos = 0

while True:
    num = int(input("Ingrese un número (0 para salir): "))
    if num == 0:
        break
    
    suma_d = sumar_digitos(num)
    print(f"La suma de los dígitos de {num} es: {suma_d}")
    
    suma_total_numeros += num
    suma_total_digitos += suma_d

print(f"\nSumatoria de todos los números ingresados: {suma_total_numeros}")
print(f"Sumatoria de todos los dígitos de esos números: {suma_total_digitos}")


# =====================================================================
# EJERCICIO 4: Número primo
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 4: Número primo")
print("="*60)

def es_primo(numero):
    if numero <= 1:
        return False
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            return False
    return True

num = int(input("Ingrese un número entero: "))
if es_primo(num):
    print(f"El número {num} ES primo.")
else:
    print(f"El número {num} NO es primo.")


# =====================================================================
# EJERCICIO 5: Frecuencia de un dígito
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 5: Frecuencia de un dígito")
print("="*60)

def calcular_frecuencia(numero, digito):
    # Convertimos ambos a string y usamos el método count()
    return str(abs(numero)).count(str(digito))

num = int(input("Ingrese un número entero: "))
dig = int(input("Ingrese un dígito (0-9): "))

frecuencia = calcular_frecuencia(num, dig)
print(f"El dígito {dig} aparece {frecuencia} veces en el número {num}.")


# =====================================================================
# EJERCICIO 6: Factorial y conteo de números
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 6: Factorial y conteo de números")
print("="*60)

def calcular_factorial(numero):
    if numero < 0:
        return "No definido (negativo)"
    factorial = 1
    for i in range(1, numero + 1):
        factorial *= i
    return factorial

cantidad_leidos = 0

while True:
    num = int(input("Ingrese un número (0 para salir): "))
    if num == 0:
        break
    
    print(f"El factorial de {num} es: {calcular_factorial(num)}")
    cantidad_leidos += 1

print(f"\nTotal de números leídos: {cantidad_leidos}")


# =====================================================================
# EJERCICIO 7: Mayor sumatoria de dígitos y menores a 10
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 7: Mayor sumatoria de dígitos y menores a 10")
print("="*60)

def sumar_digitos(numero):
    return sum(int(digito) for digito in str(abs(numero)))

mayor_suma = -1
num_con_mayor_suma = 0
contador_menor_10 = 0

while True:
    num = int(input("Ingrese un número positivo (negativo para salir): "))
    if num < 0:
        break
    
    suma_actual = sumar_digitos(num)
    
    # Comprobar si es el mayor hasta ahora
    if suma_actual > mayor_suma:
        mayor_suma = suma_actual
        num_con_mayor_suma = num
        
    # Comprobar si su suma es menor a 10
    if suma_actual < 10:
        contador_menor_10 += 1

print(f"\nEl número cuya sumatoria de dígitos fue mayor es: {num_con_mayor_suma} (Suma: {mayor_suma})")
print(f"Cantidad de números con sumatoria de dígitos menor a 10: {contador_menor_10}")


# =====================================================================
# EJERCICIO 8: Números primos, frecuencia y factorial del mayor
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 8: Números primos, frecuencia y factorial del mayor")
print("="*60)

def es_primo(numero):
    if numero <= 1: return False
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0: return False
    return True

def sumar_digitos(numero):
    return sum(int(digito) for digito in str(abs(numero)))

def calcular_frecuencia(numero, digito):
    return str(abs(numero)).count(str(digito))

def calcular_factorial(numero):
    factorial = 1
    for i in range(1, numero + 1):
        factorial *= i
    return factorial

mayor_primo = 0

while True:
    num = int(input("\nIngrese un número primo (uno NO primo para salir): "))
    
    if not es_primo(num):
        print("Número no primo detectado. Finalizando...")
        break
    
    # Si es primo, actualizamos el mayor
    if num > mayor_primo:
        mayor_primo = num
        
    print(f"La suma de los dígitos de {num} es: {sumar_digitos(num)}")
    
    dig = int(input(f"Ingrese un dígito para buscar su frecuencia en {num}: "))
    frec = calcular_frecuencia(num, dig)
    print(f"El dígito {dig} aparece {frec} veces en el número {num}.")

# Al finalizar, mostramos el factorial del mayor primo ingresado
if mayor_primo > 0:
    print(f"\nEl mayor número primo ingresado fue: {mayor_primo}")
    print(f"Su factorial es: {calcular_factorial(mayor_primo)}")
else:
    print("\nNo se ingresó ningún número primo.")


# =====================================================================
# EJERCICIO 9: Análisis de salida en pantalla
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 9: Análisis de salida")
print("="*60)
print("Inicia x=6, y=7. El bucle for da 3 vueltas (0, 1, 2).")
print("Vuelta 1: x se vuelve 7 y y se vuelve 8.")
print("Vuelta 2: x se vuelve 8 y y se vuelve 9.")
print("Vuelta 3: x se vuelve 9 y y se vuelve 10.")
print("Salida final en pantalla: 9 . 10")


# =====================================================================
# EJERCICIO 10: Corrección de errores en funciones
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 10: Corrección de errores")
print("="*60)
print("El error es que dentro de las funciones 'maximo' y 'minimo',")
print("los parámetros se llaman 'a' y 'b', pero se usan 'x' e 'y'.")
print("Al evaluar variables globales en lugar de los parámetros, el resultado es incorrecto.")
print("La solución es cambiar 'x' e 'y' por 'a' y 'b' dentro de las funciones.")


# =====================================================================
# EJERCICIO 11: Validar DNI
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 11: Validar DNI")
print("="*60)

def validar_dni(dni):
    # Verifica que sea solo números y que tenga 7 u 8 dígitos de longitud
    return dni.isdigit() and (len(dni) == 7 or len(dni) == 8)

# Ejemplo de uso
numero = input("Ingrese el DNI: ")
if validar_dni(numero):
    print("DNI Válido")
else:
    print("DNI Inválido")


# =====================================================================
# EJERCICIO 12: Longitud de la última palabra
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 12: Longitud de la última palabra")
print("="*60)

def longitud_ultima_palabra(texto):
    palabras = texto.split() # Separa por espacios
    if len(palabras) > 0:
        return len(palabras[-1]) # [-1] obtiene el último elemento
    return 0

# Ejemplo de uso
print(longitud_ultima_palabra("   Hola mundo de   Python   ")) # Imprime 6 (longitud de Python)


# =====================================================================
# EJERCICIO 13: Identificador de socios
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 13: Identificador de socios")
print("="*60)

def validar_dni(dni):
    return dni.isdigit() and 7 <= len(dni) <= 8

while True:
    nombre_completo = input("Ingrese nombre y apellido (vacío para salir): ").strip()
    
    if nombre_completo == "":
        print("Programa finalizado.")
        break
        
    # Bucle para asegurar un DNI válido
    while True:
        dni = input("Ingrese DNI: ")
        if validar_dni(dni):
            break
        print("DNI inválido. Debe tener entre 7 y 8 dígitos.")
    
    # Procesamiento para crear el identificador
    partes_nombre = nombre_completo.split()
    
    if len(partes_nombre) >= 2:
        primer_nombre = partes_nombre[0]
        apellido = partes_nombre[-1] # Tomamos el último dato como apellido
        
        cant_letras_apellido = len(apellido)
        primeros_3_dni = dni[:3] # Toma los primeros 3 caracteres
        
        identificador = f"{primer_nombre}{cant_letras_apellido}{primeros_3_dni}"
        print(f"Identificador generado: {identificador}\n")
    else:
        print("Error: Debe ingresar al menos un nombre y un apellido.\n")


# =====================================================================
# EJERCICIO 14: Función titulo() con Doctests
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 14: Función titulo() con Doctests")
print("="*60)

def titulo(texto):
    """
    Convierte la primera letra de cada palabra a mayúscula y el resto a minúsculas.
    
    >>> titulo("hola mundo")
    'Hola Mundo'
    >>> titulo("PYTHON es GENIAL")
    'Python Es Genial'
    >>> titulo("  espacios   extras  ")
    '  Espacios   Extras  '
    >>> titulo("")
    ''
    """
    # Dividimos por el espacio exacto " " para no perder los espacios extra,
    # aplicamos .capitalize() a cada palabra y volvemos a unir con espacio.
    return " ".join([palabra.capitalize() for palabra in texto.split(" ")])

# --- Para ejecutar los doctests, debes incluir esto al final del archivo ---
import doctest
doctest.testmod()
print("Pruebas ejecutadas.")