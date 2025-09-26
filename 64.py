a = int(input("Ingrese el primer número (a): "))
b = int(input("Ingrese el segundo número (b): "))

def es_multiplo(a, b):
    if b == 0:
        return "No se puede dividir entre cero"
    if a % b == 0:
        return f"{a} es múltiplo de {b}"
    else:
        return f"{a} no es múltiplo de {b}"
    
print(es_multiplo(a, b))