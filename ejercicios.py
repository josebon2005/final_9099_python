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