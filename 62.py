cal1 = float(input("Ingrese la primera calificación: "))
cal2 = float(input("Ingrese la segunda calificación: "))
cal3 = float(input("Ingrese la tercera calificación: "))

def calificacion_final(cal1, cal2, cal3):
    promedio = (cal1 + cal2 + cal3) / 3
    if promedio < 70:
        return f"Promedio: {promedio}Te vas a extra tontito"
    else:
        return f"Promedio: {promedio} ¡Aprobado cawn!"
print(calificacion_final(cal1, cal2, cal3))