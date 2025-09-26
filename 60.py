def sumatoria(lista):
    suma = 0
    for numero in lista:
        suma += numero
    return suma

def promedio(lista):
    if len(lista) == 0:
        return None  
    return sumatoria(lista) / len(lista)

datos = [10, 20, 30, 40]
print("Sumatoria:", sumatoria(datos)) 
print("Promedio:", promedio(datos))   