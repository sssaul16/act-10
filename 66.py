alumnos = [("Ana", 85), ("Luis", 60), ("María", 72), ("Carlos", 55)]
def obtener_reprobados(lista):
    reprobados = []
    for nombre, calificacion in lista:
        if calificacion < 70:
            reprobados.append(nombre)
    return reprobados

resultado = obtener_reprobados(alumnos)
print("Alumnos reprobados:", resultado) 
