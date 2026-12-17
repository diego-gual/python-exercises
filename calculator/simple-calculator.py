print("Bienvenido a la calculadora \n(Este es un ejercicio pequeño de python) \n")

rp = "Y"

while rp == "Y" or rp =="y":

    while True:
        try:
            a = float(input("Ingresa el primer numero: "))
            break
        except ValueError:
            print("\n--- --- --- --- --- --- --- --- ---")
            print("Ingresa solo numeros o decimales")
            print("--- --- --- --- --- --- --- --- ---\n")

    while True:
        try:
            b = float(input("Ingresa el segundo numero: "))
            break
        except ValueError:
            print("\n--- --- --- --- --- --- --- --- ---")
            print("Ingresa solo numeros o decimales")
            print("--- --- --- --- --- --- --- --- ---\n")
    
    r = input("\nSelecciona operacion \n \n (+) (-) (/) (*) (**) \n \n")

    if r == "*" or r == "+" or r == "-" or r == "/" or r == "**":

        print("\nLa respuesta es: ")
    
        if r == "+":
            print(a + b)
        if r == "-":
            print(a - b)
        if r == "*":
            print(a * b)
        if r == "**":
            print(a ** b)
        if r == "/":
            if b == 0:
                print("Error: No se puede dividir por 0")
            else:
                print(a / b)

    else:
        print("\n--- --- --- --- --- --- --- --- ---")
        print("Error: operacion invalida")
        print("--- --- --- --- --- --- --- --- ---")
                
    rp = input("\n¿Desea continuar? (Y/N)")

