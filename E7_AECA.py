# Guia de Aprendizaje 1
# Andersson Enrrique Cuc Astun 

from ast import For

import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.BLUE + titulo + Style.RESET_ALL)
print("Ejercicio #7 ")
print(Fore.RED)

# Inicialización de las tres listas vacías (vectores)
lista1 = []
lista2 = []
lista3 = []

# Pide 5 números enteros para rellenar el primer vector
for indice in range(1,6):
    lista1.append(int(input(" 📋Introduce el elemento %d del vector1:" % indice)))
# Pide 5 números enteros para rellenar el segundo vector
for indice in range(1,6):
    lista2.append(int(input(" 📋Introduce el elemento %d del vector2:" % indice)))
# Suma las posiciones correspondientes de ambos vectores y guarda el resultado en lista3
for indice in range(0,5):
    lista3.append(lista1[indice] + lista2[indice])
# --- Muestra el resultado ---
print("La suma de los vectores es:")
# Recorre e imprime los elementos del vector resultante en una sola línea
for numero in lista3:
    print(numero," ",end="")