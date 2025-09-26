def factorial(n):
    if n < 0:
        return None
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado

def pedir_numeros():
    contador = 0
    while True:
        entrada = input("Ingresa un número (o 'fin' para terminar): ")
        if entrada.lower() == "fin":
            break
        try:
            numero = int(entrada)
            f = factorial(numero)
            if f is None:
                print("No se puede calcular el factorial de un número negativo.")
            else:
                print(f"El factorial de {numero} es {f}")
            contador += 1
        except ValueError:
            print("Entrada inválida. Por favor ingresa un número entero.")
    print(f"\nTotal de números leídos: {contador}")

pedir_numeros()