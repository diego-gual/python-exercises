import time
import random

print("Bienvenido al juego de adivinar\n\nInstrucciones:\nColoca la dificultad y luego escoge con estrategia un numero\npara identificar si estas cerca o lejos\n")

time.sleep(2)
dif = 0

while dif not in ("D","F","N","d","f","n","X","x"):
    print("Selecciona la dificultad\n\nExtremo: (X)\n\nDificil: (D)\n\nNormal: (N)\n\nFacil: (F)\n\n")
    dif = input("\n")

if dif in ("D","d"):
    cmax = 250
if dif in ("N","n"):
    cmax = 100
if dif in ("F","f"):
    cmax = 50
if dif in ("X","x"):
    cmax = 1000

print("Escogiendo numero entre 1 y " + str(cmax))

numero = int(random.randint(1,int(cmax)))

time.sleep(1)

score = int(10_000)
intentos = int(0)

userinput = int(0)

while userinput != numero:

    while True:
        try:
            userinput= int(input("Escoge un numero \n\n"))
            break
        except ValueError:
            print("\n--- --- --- --- --- --- --- --- ---")
            print("Ingresa solo numeros")
            print("--- --- --- --- --- --- --- --- ---\n")          

    print("Calculado distancia...")
    time.sleep(0.5)

    intentos += 1

    if userinput != numero:

        score -= 100

        if userinput > numero:
            print("Tu numero es mayor al que buscas: ( " + str(userinput) + " > ??? )")
        else:
            print("Tu numero es menor al que buscas: ( " + str(userinput) + " < ??? )")

print("\n--- --- --- --- --- --- --- --- ---\n")
print("Felicidades, has ganado el juego")
print("\n--- --- --- --- --- --- --- --- ---\n")

print("Score alcanzado: " + str(score))
print("Intentos totales: " + str(intentos))

time.sleep(10)



