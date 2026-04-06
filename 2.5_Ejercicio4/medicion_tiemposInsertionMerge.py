import random
import time
import matplotlib.pyplot as plt
import seaborn as sns

# --- ALGORITMOS ---

def insertion_sort(arr):
    for i in range(1, len(arr)):
        clave = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > clave:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = clave
    return arr

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(arr):
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

# --- EXPERIMENTACIÓN ---

def medir_tiempos():
    tamanos = [10, 50, 100, 500, 1000, 5000]
    tiempos_insertion = []
    tiempos_merge = []

    print(f"{'N':<10} | {'Insertion Sort (s)':<20} | {'Merge Sort (s)':<20}")
    print("-" * 55)

    for n in tamanos:
        # Generar datos aleatorios
        lista_base = [random.randint(-1000, 1000) for _ in range(n)]
        
        # Medir Insertion Sort
        lista_is = lista_base.copy()
        inicio = time.time()
        insertion_sort(lista_is)
        t_is = time.time() - inicio
        tiempos_insertion.append(t_is)

        # Medir Merge Sort
        lista_ms = lista_base.copy()
        inicio = time.time()
        merge_sort(lista_ms)
        t_ms = time.time() - inicio
        tiempos_merge.append(t_ms)

        print(f"{n:<10} | {t_is:<20.6f} | {t_ms:<20.6f}")

    return tamanos, tiempos_insertion, tiempos_merge

if __name__ == "__main__":
    n, t_is, t_ms = medir_tiempos() # Cambiado a medir_tiempo para seguir tu estructura

    # --- GRÁFICA COMPARATIVA ---
    plt.figure(figsize=(10, 6))
    sns.set_style("whitegrid")
    
    sns.lineplot(x=n, y=t_is, label="Insertion Sort $O(n^2)$", marker='o')
    sns.lineplot(x=n, y=t_ms, label="Merge Sort $O(n \log n)$", marker='s')
    
    plt.xlabel("Cantidad de datos (N)")
    plt.ylabel("Tiempo de ejecución (s)")
    plt.title("Comparativa: Insertion Sort vs Merge Sort")
    plt.legend()
    
    print("\nGenerando gráfica comparativa...")
    plt.show()