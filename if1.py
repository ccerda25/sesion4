#leer la nota de un estudiante y decir si aprobó o su aprendizaje es inicial
from colorama import Fore, Style
Grade = int(input("Digite su nota final: "))

if Grade >= 70:
    print(Fore.GREEN + "Felicidades, aprobó la clase")
else:
    print(Fore.RED + "Su aprendizaje es inicial")
print(Style.RESET_ALL)