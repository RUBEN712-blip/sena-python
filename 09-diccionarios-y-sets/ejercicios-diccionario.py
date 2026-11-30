# =====================================================================
# EJERCICIO 1: Diccionario de Divisas
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 1: Diccionario de Divisas")
print("="*60)

divisas = {'Euro':'€', 'Dollar':'$', 'Yen':'¥'}
moneda = input("Introduce una divisa (Euro, Dollar, Yen): ").capitalize()

# Usamos .get() para buscar. Si no lo encuentra, devuelve el mensaje por defecto.
simbolo = divisas.get(moneda, "La divisa no está en el diccionario.")
print(simbolo)


# =====================================================================
# EJERCICIO 2: Datos del usuario
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 2: Guardar datos en diccionario")
print("="*60)

datos_usuario = {}
datos_usuario['nombre'] = input("Ingrese su nombre: ")
datos_usuario['edad'] = input("Ingrese su edad: ")
datos_usuario['direccion'] = input("Ingrese su dirección: ")
datos_usuario['telefono'] = input("Ingrese su teléfono: ")

print(f"\n{datos_usuario['nombre']} tiene {datos_usuario['edad']} años, vive en {datos_usuario['direccion']} y su número de teléfono es {datos_usuario['telefono']}.")


# =====================================================================
# EJERCICIO 3: Operaciones con Lista de Números
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 3: Operaciones con Lista")
print("="*60)

# Función que devuelve la lista como un string
def lista_a_string(lista):
    return ", ".join(map(str, lista))

numeros = [45, 12, 89, 3, 56, 7, 99, 23]
print("Lista original:")
for n in numeros: print(n)

print(f"\nLista en formato string: {lista_a_string(numeros)}")

numeros.sort()
print(f"\nLista ordenada: {numeros}")
print(f"Longitud de la lista: {len(numeros)}")

buscar = int(input("\nIngrese un número para buscar en la lista: "))
if buscar in numeros:
    print(f"El número {buscar} está en la lista en el índice {numeros.index(buscar)}.")
else:
    print(f"El número {buscar} NO está en la lista.")


# =====================================================================
# EJERCICIO 4: Precios de Frutas
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 4: Precios de Frutas")
print("="*60)

frutas = {'Plátano': 2000, 'Manzana': 1200, 'Pera': 1000, 'Naranja': 500}
fruta_usuario = input("¿Qué fruta deseas? ").capitalize()

if fruta_usuario in frutas:
    kilos = float(input(f"¿Cuántos kilos de {fruta_usuario} quieres? "))
    total = frutas[fruta_usuario] * kilos
    print(f"{kilos} kilos de {fruta_usuario} cuestan ${total}")
else:
    print("La fruta no está en el diccionario.")


# =====================================================================
# EJERCICIO 5: Formato de Fecha
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 5: Formato de Fecha")
print("="*60)

meses = {1: 'enero', 2: 'febrero', 3: 'marzo', 4: 'abril', 5: 'mayo', 6: 'junio', 
         7: 'julio', 8: 'agosto', 9: 'septiembre', 10: 'octubre', 11: 'noviembre', 12: 'diciembre'}

fecha = input("Introduce una fecha en formato dd/mm/aaaa: ")
dia, mes, anio = fecha.split('/')
print(f"{dia} de {meses[int(mes)]} de {anio}")


# =====================================================================
# EJERCICIO 6: Créditos de Asignaturas
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 6: Créditos de Asignaturas")
print("="*60)

creditos = {'Matemáticas': 6, 'Física': 4, 'Química': 5}
total_creditos = 0

for asignatura, cred in creditos.items():
    print(f"{asignatura} tiene {cred} créditos.")
    total_creditos += cred

print(f"El número total de créditos del curso es: {total_creditos}")


# =====================================================================
# EJERCICIO 7: Diccionario Dinámico
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 7: Diccionario Dinámico")
print("="*60)

persona = {}
while True:
    clave = input("Introduce una clave (ej. nombre, edad) o 'salir' para terminar: ")
    if clave.lower() == 'salir':
        break
    valor = input(f"Introduce el valor para '{clave}': ")
    persona[clave] = valor
    print("Diccionario actual:", persona, "\n")


# =====================================================================
# EJERCICIO 8: Cesta de la Compra
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 8: Cesta de la Compra")
print("="*60)

cesta = {}
while True:
    articulo = input("Introduce un artículo (o 'fin' para terminar): ")
    if articulo.lower() == 'fin':
        break
    precio = float(input(f"Introduce el precio de '{articulo}': "))
    cesta[articulo] = precio

print("\nLista de la compra:")
total = 0
for articulo, precio in cesta.items():
    print(f"{articulo}: ${precio}")
    total += precio
print(f"Total: ${total}")


# =====================================================================
# EJERCICIO 9: Traductor Español-Inglés
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 9: Traductor Español-Inglés")
print("="*60)

# Entrada de ejemplo: hola:hello,perro:dog,gato:cat
entrada = input("Introduce palabras (español:inglés) separadas por comas:\n")
diccionario_trad = {}

pares = entrada.split(',')
for par in pares:
    esp, ing = par.split(':')
    diccionario_trad[esp.strip().lower()] = ing.strip().lower()

frase = input("\nIntroduce una frase en español para traducir: ")
palabras_frase = frase.split()

print("\nTraducción:")
for palabra in palabras_frase:
    # Buscamos la palabra. Si no está, se deja igual (por eso el .get(palabra, palabra))
    print(diccionario_trad.get(palabra.lower(), palabra), end=" ")
print() # Salto de línea final


# =====================================================================
# EJERCICIO 10: Gestión de Facturas
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 10: Gestión de Facturas")
print("="*60)

facturas = {}
cobrado = 0
pendiente = 0

while True:
    print("\n--- MENÚ FACTURAS ---")
    print("1. Añadir nueva factura")
    print("2. Pagar factura existente")
    print("3. Terminar")
    opcion = input("Elige una opción (1-3): ")

    if opcion == '1':
        num_factura = input("Número de factura: ")
        coste = float(input("Coste de la factura: "))
        facturas[num_factura] = coste
        pendiente += coste
    elif opcion == '2':
        num_factura = input("Número de factura a pagar: ")
        if num_factura in facturas:
            cobrado += facturas[num_factura]
            pendiente -= facturas[num_factura]
            del facturas[num_factura]
            print("Factura pagada con éxito.")
        else:
            print("La factura no existe.")
    elif opcion == '3':
        break
    else:
        print("Opción no válida.")
    
    print(f"Cantidad cobrada hasta el momento: ${cobrado}")
    print(f"Cantidad pendiente de cobro: ${pendiente}")


# =====================================================================
# EJERCICIO 11: Base de Datos de Clientes
# =====================================================================
print("\n" + "="*60)
print("EJERCICIO 11: Gestión de Clientes")
print("="*60)

clientes = {}

while True:
    print("\n--- MENÚ CLIENTES ---")
    print("(1) Añadir cliente")
    print("(2) Eliminar cliente")
    print("(3) Mostrar cliente")
    print("(4) Listar todos los clientes")
    print("(5) Listar clientes preferentes")
    print("(6) Terminar")
    opcion = input("Elige una opción: ")

    if opcion == '1':
        nif = input("NIF: ")
        nombre = input("Nombre: ")
        direccion = input("Dirección: ")
        telefono = input("Teléfono: ")
        correo = input("Correo: ")
        preferente_str = input("¿Es preferente? (si/no): ").lower()
        preferente = preferente_str == 'si'
        
        clientes[nif] = {
            'nombre': nombre, 'direccion': direccion, 
            'telefono': telefono, 'correo': correo, 'preferente': preferente
        }
        print("Cliente añadido.")

    elif opcion == '2':
        nif = input("NIF del cliente a eliminar: ")
        if nif in clientes:
            del clientes[nif]
            print("Cliente eliminado.")
        else:
            print("Cliente no encontrado.")

    elif opcion == '3':
        nif = input("NIF del cliente a mostrar: ")
        if nif in clientes:
            print(f"Datos de {nif}: {clientes[nif]}")
        else:
            print("Cliente no encontrado.")

    elif opcion == '4':
        print("\nLista de todos los clientes:")
        for nif, datos in clientes.items():
            print(f"{nif} - {datos['nombre']}")

    elif opcion == '5':
        print("\nLista de clientes preferentes:")
        for nif, datos in clientes.items():
            if datos['preferente']:
                print(f"{nif} - {datos['nombre']}")

    elif opcion == '6':
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida.")