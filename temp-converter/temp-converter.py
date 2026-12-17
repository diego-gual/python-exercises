print("Bienvenido al conversor de temperatura \n(Este es un ejercicio pequeño de python) \n")

rp = "Y"

while rp == "Y" or rp == "y":

    print("Selecciona la conversion \n")
    print(" (1) Celsius a Fahrenheit")
    print(" (2) Fahrenheit a Celsius")
    print(" (3) Celsius a Kelvin")
    print(" (4) Kelvin a Celsius \n")

    r = input("")

    if r in ("1","2","3","4"):

        while True:
            try:
                a = float(input("\nIngresa la temperatura: "))
                break
            except ValueError:
                print("\n--- --- --- --- --- --- --- --- ---")
                print("Ingresa solo numeros o decimales")
                print("--- --- --- --- --- --- --- --- ---\n")

        if r == "1" or r == "3":
            minimo = -273.15
        if r == "2":
            minimo = -459.67
        if r == "4":
            minimo = 0

        if a < minimo:
            print("\n--- --- --- --- --- --- --- --- ---")
            print("Error: esa temperatura esta por debajo del cero absoluto")
            print("--- --- --- --- --- --- --- --- ---")

        else:
            print("\nLa respuesta es: ")

            if r == "1":
                print(round(a * 9 / 5 + 32, 2), "°F")
            if r == "2":
                print(round((a - 32) * 5 / 9, 2), "°C")
            if r == "3":
                print(round(a + 273.15, 2), "K")
            if r == "4":
                print(round(a - 273.15, 2), "°C")

    else:
        print("\n--- --- --- --- --- --- --- --- ---")
        print("Error: opcion invalida")
        print("--- --- --- --- --- --- --- --- ---")

    rp = input("\n¿Desea continuar? (Y/N)")