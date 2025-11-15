#Usando While, escribe un programa que muestre la tabla de multiplicar del 5, pero deberá mostrar únicamente los números pares multiplicadospor 5
def tabla_multiplicar_5_pares():
    print("=" * 40)
    print("TABLA DE MULTIPLICAR DEL 5 - NÚMEROS PARES")
    print("=" * 40)
    numero = 1
    while numero <= 10:
        resultado = numero * 5
        if resultado % 2 == 0:
            print(f"5 x {numero} = {resultado}")
        numero += 1
    print()

tabla_multiplicar_5_pares()

#utilizando for, escribe un programa que muestre la tabla de multiplicar del 5, pero deberá mostrar únicamente los números impares multiplicados por 5
def tabla_multiplicar_5_impares():
    print("=" * 40)
    print("TABLA DE MULTIPLICAR DEL 5 - NÚMEROS IMPARES")
    print("=" * 40)
    for numero in range(1, 11):
        resultado = numero * 5
        if resultado % 2 != 0:
            print(f"5 x {numero} = {resultado}")
    print()

tabla_multiplicar_5_impares()
#utilizando while, escribe un programa que muestre la suma de los números pares que hay desde el 1 hasta el 30, al finalizar el programa debe mostrar por pantalla el resultado de la suma
def suma_numeros_pares():
    print("=" * 40)
    print("SUMA DE NÚMEROS PARES DEL 1 AL 30")
    print("=" * 40)
    suma = 0
    numero = 1
    while numero <= 30:
        if numero % 2 == 0:
            suma += numero
        numero += 1
    print(f"La suma de los números pares del 1 al 30 es: {suma}")
    print()
suma_numeros_pares()

#utilizando for, escribe un programa que muestre la suma de los números impares que hay desde el 1 hasta el 30, al finalizar el programa debe mostrar por pantalla el resultado de la suma
def suma_numeros_impares():
    print("=" * 40)
    print("SUMA DE NÚMEROS IMPARES DEL 1 AL 30")
    print("=" * 40)
    suma = 0
    for numero in range(1, 31):
        if numero % 2 != 0:
            suma += numero
    print(f"La suma de los números impares del 1 al 30 es: {suma}")
    print()
suma_numeros_impares()