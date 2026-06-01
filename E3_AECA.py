# Guia de Aprendizaje 1
# Andersson Enrrique Cuc Astun 

import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.BLUE + titulo + Style.RESET_ALL)
print("Ejercicio #3 ")
print(Fore.CYAN)


# Lista vacía para almacenar las notas que ingrese el usuario
notas = []
# Bucle que se ejecuta 5 veces (del 1 al 5) para pedir cada nota
for indice in range (1,6):
    # Bucle infinito que no se detiene hasta que se introduzca una nota válida
    while True:
        # Solicita la nota al usuario, la convierte a entero y la guarda
        nota = int (input(" 📋 Introduce la nota %s:" % indice))
        # Si la nota está entre 0 y 100, rompe el bucle 'while' para continuar
        if  nota>=0 and nota<=100: break  
    # Agrega la nota validada a la lista 'notas'
    notas.append(nota)

# --- Muestro resultados ---

# Cambia el color del texto de la consola a amarillo (requiere la librería colorama)
print(Fore.YELLOW)
# Imprime el encabezado de las notas sin dar un salto de línea al final
print("Notas: ", end="")
# Bucle para recorrer e imprimir cada nota de la lista una al lado de la otra
for nota in notas:
    print (f"📋 {nota}", end=" ")  
# Calcula y muestra la nota media (suma de todas las notas dividida entre el total de notas)
print("📋 Nota media: ", sum(notas)/len(notas))
# Busca y muestra la nota con el valor más alto en la lista
print("✅ Nota mayor: ", max(notas))
# Busca y muestra la nota con el valor más bajo en la lista
print("✖️ Nota menor: ", min(notas))