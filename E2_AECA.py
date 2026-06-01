# Guia de Aprendizaje 1
# Andersson Enrrique Cuc Astun 

import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print("Ejercicio #2 ")
print(Fore.RED)

lista1 = []
lista2 = []
# Recorro la lista1 y leo cada elemnto por teclado
for indice in range (1,6):
    lista1.append(input(" 📋 Dame la cadena %s:" % indice))

#Copio la lista1 en la lista2 en orden inverso 
lista2 = lista1[::-1 ]
                
# Recorro el vector2 para mostrarlo 
for cadena in lista2:
    print (f"📋 {cadena}")
