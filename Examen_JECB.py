# JECB
# Examen Final de 2da Unidad




print("-----------------------------------------")
print("    Bienvenido al Menú de Restaurante    ")
print("-----------------------------------------")

print("\n---------------------------")
print("   1. Agregar un plato     ")
print("   2. Eliminar un plato    ")
print("   3. Mostrar el menú      ")
print("   0. Salir del programa   ")
print("---------------------------")

opcion = int(input("\n Elije la opción que deseas ejecutar: "))

while opcion == 1:
    plato = input(print(" Ingrese el nombre del plato que desea agregar: "))
    if plato:
        print(f" Se guardo {plato} dentro del menú")
    else:
        print(f" No se pudo agregar el plato dentro del menú")
 while opcion == 2:
     plato = input(print(" Que plato desea eliminar del menú: "))
     if plato:
        print(f" Se elimino {plato} dentro del menú")
    else:
        print(f" No se pudo eliminar el plato dentro del menú")
while opcion == 3:
    plato = input(print(""))
while opcion == 0:
    plato= input(print("Saliendo del programa"))

