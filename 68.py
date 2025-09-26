def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
def programa_primo():
    while True:
        entrada = input("Ingresa un número entero (o 'fin' para salir): ")
        if entrada.lower() == "fin":
            print("Programa finalizado.")
            break
        try:
            numero = int(entrada)
            if es_primo(numero):
                print(f"{numero} es un número primo.")
            else:
                print(f"{numero} no es primo.")
        except ValueError:
            print("Entrada inválida. Ingresa un número entero.")

programa_primo()