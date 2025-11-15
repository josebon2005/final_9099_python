#Usando While, escribe un programa que muestre la tabla de multiplicar del 5, pero deberá mostrar únicamente los números impares multiplicadospor 5
def tabla_multiplicar_impares():
    print("=" * 40)
    print("TABLA DE MULTIPLICAR DEL 5 - NÚMEROS IMPARES")
    print("=" * 40)
    numero = 1
    while numero <= 10:
        if numero % 2 != 0:  # Verifica si el número es impar
            resultado = numero * 5
            print(f"5 x {numero} = {resultado}")
        numero += 1
    print()

tabla_multiplicar_impares()

#Usando While, escribe un programa que muestre la tabla de multiplicar del 5, pero deberá mostrar únicamente los números pares multiplicadospor 5
def tabla_multiplicar_pares():
    print("=" * 40)
    print("TABLA DE MULTIPLICAR DEL 5 - NÚMEROS PARES")
    print("=" * 40)
    numero = 1
    while numero <= 10:
        if numero % 2 == 0:  # Verifica si el número es par
            resultado = numero * 5
            print(f"5 x {numero} = {resultado}")
        numero += 1
    print()

tabla_multiplicar_pares()
