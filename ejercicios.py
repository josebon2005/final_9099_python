#Usando While, escribe un programa que muestre la tabla de multiplicar del 5, pero deberá mostrar únicamente los números impares multiplicadospor 5
def tabla_multiplicar_impares():
    numero = 1
    while numero <= 10:
        if numero % 2 != 0:  # Verifica si el número es impar
            resultado = numero * 5
            print(f"5 x {numero} = {resultado}")
        numero += 1
tabla_multiplicar_impares()
