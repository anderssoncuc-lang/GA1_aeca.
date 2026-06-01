# Guia de Aprendizaje 1
# Andersson Enrrique Cuc Astun 

from ast import For

import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print("Ejercicio #8 ")
print(Fore.BLUE)

nombres = []
edades = []
# Inicializo las listas hasta que introduzca un
while True:
    nombre = input("Dime el nombre de un alumno:")
    if nombre != "*":
        nombres.append(nombre)
        edades.append(int(input("Dime su edad:")))
    if nombre == "*":
        break;

# Calcular la edad máxima
edad_max = max(edades)
# Alumnos mayores de edad
print("Alumnos mayores de edad")
print("=====================")
for nombre, edad in zip(nombres, edades):
    if edad >= 18:
        print (nombre)

# Alumnos mayores
print("Alumnos mayores")
print("======================")
for nombre, edad in zip(nombres, edades):
    if edad == edad_max:
        print (nombre)