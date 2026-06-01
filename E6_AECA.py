# Guia de Aprendizaje 1
# Andersson Enrrique Cuc Astun 

from ast import For

import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.BLACK + titulo + Style.RESET_ALL)
print("Ejercicio #6 ")
print(Fore.MAGENTA)

dias = [31,28,31,30,31,30,31,31,30,31,30,31]
nombre_mes = ["Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre",
              "Julio", "Agosto","Septiembre","Octubre","Noviembre","Diciembre"]

while True:
    mes = int(input(" 🗓️ Introduce el número del mes (1-12): "))
    if mes < 1 or mes > 12 :
        print (" ❌ Error: mes incorrecto.")
    if  mes>=1 and mes <=12:
        break
print (f" 📋 El mes de {nombre_mes[mes-1]} tiene {dias[mes-1]} días.")
