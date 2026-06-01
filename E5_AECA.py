# Guia de Aprendizaje 1
# Andersson Enrrique Cuc Astun 

from ast import For

import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.WHITE + titulo + Style.RESET_ALL)
print("Ejercicio #5 ")
print(Fore.YELLOW)

import random
lista = []
for indice in range (1,11):
    lista.append(random.randint(1,10))
# Ordeno la lista 
lista.sort()

#Recorro el vector Ordenado 
for numero in lista:
   print(numero, "", end="")    