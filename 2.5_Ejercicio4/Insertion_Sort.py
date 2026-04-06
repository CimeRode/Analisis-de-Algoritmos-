# --- ALGORITMO: INSERTION SORT (Ordenamiento por Inserción) ---

def insertion_sort(arr):
    # Recorremos desde el segundo elemento hasta el final
    for i in range(1, len(arr)):
        clave = arr[i]
        j = i - 1
        
        # Desplazar elementos que son mayores que la clave
        while j >= 0 and arr[j] > clave:
            arr[j + 1] = arr[j]
            j -= 1
        
        # Insertar la clave en su posición correcta
        arr[j + 1] = clave
    return arr

if __name__ == "__main__":
    # Arreglo construido con mi documento 1000761261
    mi_arreglo = [1, 1, 1, 1, 7, 6, 1, 2, 6, 1]
    
    print("EJECUCIÓN: INSERTION SORT")
    print("-" * 30)
    print(f"Original: {mi_arreglo}")
    
    arreglo_ordenado = insertion_sort(mi_arreglo.copy())
    
    print(f"Ordenado: {arreglo_ordenado}")
    print("-" * 30)