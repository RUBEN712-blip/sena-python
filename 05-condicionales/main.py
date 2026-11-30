"""
#Estructura de control que me permite controlar el flujo del programa
 Condicional IF

 SI se_cumple_esta_condición:
    Ejecutar grupo de instruccciones
 SI NO:
    Se Ejecutan otro grupo de instruccciones

 en python

if condicion:
    instrucciones
else:
    otras instrucciones
"""

# Ejemplo 1

print("######## EJEMPLO 1 ########")

color = "rojo"
#operador de comparacion ==
if color == "rojo" :
    print("El color es ROJO")
else:
    print("El color No es ROJO")

 #color = "rojo"
#operador de comparacion ==
color = input("Adivina cual es mi color favorito: ")
if color == "rojo" :
    print("El color es ROJO")
else:
    print("Color incorrecto!! ")



print("\n######## EJEMPLO 2 ########")

year = 2021 #variable que me compare el año

if year >= 2022:
    print("Estamos de 2022 en adelante!!")
else:
    print("Es un año anterior al 2022")


print("\n######## EJEMPLO 2 ########")

#year = 2021 #variable que me compare el año
year = int(input("¿En que año estamos?"))
if year >= 2020:
    print("Estamos de 2021 en adelante!")
else:
    print("Es un año anterior al 2021")


print("\n######## EJEMPLO 3 ########")

nombre = "ruben figueroa"
ciudad = "Popayán"
continente = "America"
edad = 20
mayoria_edad = 18

if edad >= mayoria_edad:
    #instrucciones
    print(f"{nombre} es mayor de edad !!")
    if continente != "America":
        print("El usuario No es Americano")
    else:
        print(f"Es americano y de {ciudad}")
else:
    print(f"{nombre} No es mayor de edad")


print("\n######## EJEMPLO 4 ########")

dia = int(input("Introduce el numero del dia de la semana"))

if dia == 1:
    print("Es lunes")
else:
    if dia == 2:
        print("Es martes")
    else:
        if dia == 3:
            print("Es miercoles")
        else:
            if dia == 4:
                print("Es jueves")
            else:
                if dia == 5:
                    print("Es viernes")
                else:
                    if dia == 6:
                        print("Es sabado")
                    else:
                        if dia == 7:
                            print("Es Domingo")


dia = int(input("Introduce el numero del dia de la semana: "))

if dia == 1:
    print("Es lunes")
elif dia == 2:
    print("Es martes")
elif dia == 3:
    print("Es miercoles")
elif dia == 4:
    print("Es jueves")
elif dia == 5:
    print("Es viernes")
elif dia == 6:
    print("Es sabado")
elif dia == 7:
    print("Es Domingo")


print("\n######## EJEMPLO 5 ########")

edad_minima = 18
edad_maxima = 65
edad_oficial = int(input("¿Tienes edad de trabajar? Digite su edad !! "))

if edad_oficial >= 18 and edad_oficial <= 65:
    print("Esta en edad de trabajar !! ")
else:
    print("NO Esta en edad de trabajar !! ")


print("\n######## EJEMPLO 6 ########")

pais = "Alemania"

if pais == "Mexico" or pais == "España" or pais == "Colombia":
    print(f"{pais} es un pais de habla hispana !!")
else:
    print(f"{pais} NO es un pais de habla hispana !!")



print("\n######## EJEMPLO 7 ########")

pais = "Colombia"

if not(pais == "Mexico" or pais == "España" or pais == "Colombia"):
    print(f"{pais} No es un pais de habla hispana !!")
else:
    print(f"{pais} Si es un pais de habla hispana !!")


print("\n######## EJEMPLO 8 ########")

pais = "España"

if pais != "Mexico" and pais != "España" and pais != "Colombia":
    print(f"{pais} No es un pais de habla hispana !!")
else:
    print(f"{pais} Si es un pais de habla hispana !!")


    























