#Usando While, escribe un programa que muestre la tabla de multiplicar del 5, pero deberá mostrar únicamente los números pares multiplicadospor 5
def tabla_multiplicar_5_pares():
    numero = 1
    while numero <= 10:
        resultado = numero * 5
        if resultado % 2 == 0:
            print(f"5 x {numero} = {resultado}")
        numero += 1
tabla_multiplicar_5_pares()
