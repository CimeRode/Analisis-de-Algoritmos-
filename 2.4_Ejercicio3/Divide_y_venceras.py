# --- ALGORITMO: EL PROBLEMA DEL SUBARREGLO MÁXIMO ---
# --- PARADIGMA: DIVIDE Y VENCERÁS ---

def max_crossing_subarray(arr, low, mid, high):
    """
    Encuentra el subarreglo máximo que cruza el punto medio.
    """
    # 1. Buscar la suma máxima hacia la izquierda desde el centro
    left_sum = float("-inf")
    suma = 0
    max_left = mid
    for i in range(mid, low - 1, -1):
        suma = suma + arr[i]
        if suma > left_sum:
            left_sum = suma
            max_left = i
    
    # 2. Buscar la suma máxima hacia la derecha desde el centro
    right_sum = float("-inf")
    suma = 0
    max_right = mid + 1
    for j in range(mid + 1, high + 1):
        suma = suma + arr[j]
        if suma > right_sum:
            right_sum = suma
            max_right = j
    
    # Retorna los índices del rango cruzado y la suma total combinada
    return max_left, max_right, left_sum + right_sum


def max_subarray_divide_conquer(arr, low, high):
    """
    Función recursiva principal que divide el arreglo.
    """
    # CASO BASE: Si el arreglo tiene un solo elemento
    if low == high:
        return low, high, arr[low]

    # DIVIDIR: Calcular el punto medio
    mid = (low + high) // 2 

    # CONQUISTAR: Llamadas recursivas para las dos mitades
    # 1. Mitad izquierda
    left_low, left_high, left_sum = max_subarray_divide_conquer(arr, low, mid)
    # 2. Mitad derecha
    right_low, right_high, right_sum = max_subarray_divide_conquer(arr, mid + 1, high)
    # 3. Caso cruzado (subarreglo que pasa por el medio)
    cross_low, cross_high, cross_sum = max_crossing_subarray(arr, low, mid, high)

    # COMBINAR: Comparar los tres casos y retornar el mayor
    if left_sum >= right_sum and left_sum >= cross_sum:
        return left_low, left_high, left_sum
    elif right_sum >= left_sum and right_sum >= cross_sum:
        return right_low, right_high, right_sum
    else:
        return cross_low, cross_high, cross_sum


if __name__ == "__main__":
    # Arreglo construido con mi documento 1000761261
    # [1, -1, 1, -1, 7, -6, 1, -2, 6, -1]
    mi_arreglo = [1, -1, 1, -1, 7, -6, 1, -2, 6, -1]
    
    print("EJECUCIÓN: PROBLEMA DEL SUBARREGLO MÁXIMO (DIVIDE Y VENCERÁS)")
    print("-" * 60)
    
    n = len(mi_arreglo)
    inicio, fin, suma_max = max_subarray_divide_conquer(mi_arreglo, 0, n - 1)
    
    print(f"Arreglo de entrada: {mi_arreglo}")
    print(f"Subarreglo máximo encontrado: {mi_arreglo[inicio : fin + 1]}")
    print(f"Suma total: {suma_max}")
    print(f"Rango de índices: [{inicio} a {fin}]")
    print("-" * 60)