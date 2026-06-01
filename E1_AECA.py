# Guia de Aprendizaje 1
# Andersson Enrrique Cuc Astun 

import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.RED + titulo + Style.RESET_ALL)
print("Ejercicio #1 ")
print(Fore.GREEN)



import random 
lista_numeros = []

#Primer Recorrido para leer la lista
for indice in range (1,11):
    lista_numeros.append(random.randint(1,10))
# Segundo recorrido para mostrar el resultado 
for numero in lista_numeros:
    print (f"📋 {numero}, {numero ** 2}, {numero ** 3}")