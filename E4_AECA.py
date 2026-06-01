# Guia de Aprendizaje 1
# Andersson Enrrique Cuc Astun 

import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print("Ejercicio #4 ")
print(Fore.BLUE)

# Lista vacía que se utilizará para almacenar los números introducidos
lista = []
# Solicita el primer número al usuario y lo convierte a un valor entero
numero = int(input("Introduce un número en la lista:"))
# Bucle que se ejecutará mientras el número introducido sea mayor o igual a 0
while numero>=0:
    # Agrega el número actual al final de la lista
    lista. append (numero)
    # Solicita el siguiente número para volver a evaluar la condición del bucle
    numero = int(input(" 📋 Introduce un número en la lista:"))

# Bucle que recorre cada elemento que se guardó en la lista
for numero in lista:
    # Imprime el número seguido de un espacio, manteniendo todo en la misma línea
    print(numero," ",end="")
