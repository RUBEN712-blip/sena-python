from io import open
import pathlib
import shutil

# Abrir un archivo 
ruta = str(pathlib.Path().absolute()) + "/fichero_texto.txt"
archivo = open(ruta, "a+")

# EScribir en el archivo
archivo.write("***************\Soy un texto metido desde python***************\n")

# Cerrar el archivo
archivo.close()

# Abrir un archivo 
ruta = str(pathlib.Path().absolute()) + "/fichero_texto.txt"
archivo_lectura = open(ruta, "r")

# Leer el archivo
#contenido = archivo_lectura.read()
#print(contenido)

# leer contenido y guardarlo en una lista
lista = archivo_lectura.readlines()
archivo_lectura.close()

for frase in lista:
    print("-" + frase.upper())

# copiar archivo 
"""
ruta_original = str(pathlib.Path().absolute()) + "/fichero_texto.txt"
ruta_nueva = str(pathlib.Path().absolute()) + "/fichero_copiado.txt"
shutil.copyfile(ruta_original, ruta_nueva)

# mover 
ruta_original = str(pathlib.Path().absolute()) + "/fichero_copiado.txt"
ruta_nueva = str(pathlib.Path().absolute()) + "/fichero_copiado_Nuevo.txt"

shutil.move(ruta_original, ruta_nueva)
"""
#eliminar 
import os 
ruta_nueva = str(pathlib.Path().absolute()) + "/fichero_copiado_Nuevo.txt"

os.remove(ruta_nueva)