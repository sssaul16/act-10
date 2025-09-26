base = float(input("Ingrese la base del rectángulo: "))
altura = float(input("Ingrese la altura del rectángulo: "))

def perimetro_rectangulo(base, altura):
    perimetro = 2 * (base + altura)
    return perimetro
print("El perímetro del rectángulo es:", perimetro_rectangulo(base, altura))