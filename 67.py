def ordena_creciente(lista):
    return sorted(lista)

def ordena_decreciente(lista):
    return sorted(lista, reverse=True)

def elimina_por_indice(lista, indice):
    if 0 <= indice < len(lista):
        return lista.pop(indice)
    else:
        return "Índice fuera de rango"


def elimina_por_dato(lista, dato):
    if dato in lista:
        lista.remove(dato)
    return lista


def estadisticas(lista):
    if not lista:
        return None, None, None
    promedio = sum(lista) / len(lista)
    maximo = max(lista)
    minimo = min(lista)
    return promedio, maximo, minimo

def programa():
    datos = []
    while True:
        print("\nMenú de opciones:")
        print("1. Agregar número a la lista")
        print("2. Ordenar creciente")
        print("3. Ordenar decreciente")
        print("4. Eliminar por índice")
        print("5. Eliminar por dato")
        print("6. Mostrar promedio, máximo y mínimo")
        print("7. Mostrar lista actual")
        print("8. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            try:
                num = float(input("Ingresa un número: "))
                datos.append(num)
            except ValueError:
                print("Entrada inválida.")
        elif opcion == "2":
            datos = ordena_creciente(datos)
            print("Lista ordenada creciente:", datos)
        elif opcion == "3":
            datos = ordena_decreciente(datos)
            print("Lista ordenada decreciente:", datos)
        elif opcion == "4":
            try:
                idx = int(input("Índice a eliminar: "))
                eliminado = elimina_por_indice(datos, idx)
                print("Elemento eliminado:", eliminado)
            except ValueError:
                print("Entrada inválida.")
        elif opcion == "5":
            try:
                val = float(input("Dato a eliminar: "))
                datos = elimina_por_dato(datos, val)
                print("Lista actualizada:", datos)
            except ValueError:
                print("Entrada inválida.")
        elif opcion == "6":
            prom, maxi, mini = estadisticas(datos)
            if prom is None:
                print("La lista está vacía.")
            else:
                print(f"Promedio: {prom:.2f}, Máximo: {maxi}, Mínimo: {mini}")
        elif opcion == "7":
            print("Lista actual:", datos)
        elif opcion == "8":
            print("Programa finalizado.")
            break
        else:
            print("Opción no válida.")

programa()