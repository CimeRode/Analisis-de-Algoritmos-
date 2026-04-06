import random
import time
import matplotlib.pyplot as plt
import seaborn as sns

# --- ALGORITMO: DIVIDE Y VENCERÁS ---
def max_crossing_subarray(arr, low, mid, high):
    left_sum = float("-inf")
    suma = 0
    max_left = mid

    for i in range(mid, low - 1, -1):
        suma = suma + arr[i]
        if suma > left_sum:
            left_sum = suma
            max_left = i
    
    right_sum = float("-inf")
    suma = 0
    max_right = mid + 1

    for j in range(mid + 1, high + 1):
        suma = suma + arr[j]
        if suma > right_sum:
            right_sum = suma
            max_right = j
    
    return max_left, max_right, left_sum + right_sum

def max_subarray_divide_conquer(arr, low, high):
    if low == high:
        return low, high, arr[low]

    mid = (low + high) // 2 

    left_low, left_high, left_sum = max_subarray_divide_conquer(arr, low, mid)
    right_low, right_high, right_sum = max_subarray_divide_conquer(arr, mid + 1, high)
    cross_low, cross_high, cross_sum = max_crossing_subarray(arr, low, mid, high)

    if left_sum >= right_sum and left_sum >= cross_sum:
        return left_low, left_high, left_sum
    elif right_sum >= left_sum and right_sum >= cross_sum:
        return right_low, right_high, right_sum
    else:
        return cross_low, cross_high, cross_sum

# --- ALGORITMO: FUERZA BRUTA ---
def max_subarray_bruteforce(arr):
    max_sum = float("-inf")
    inicio = 0
    fin = 0

    for i in range(len(arr)):
        suma_actual = 0
        for j in range(i, len(arr)):
            suma_actual = suma_actual + arr[j]

            if suma_actual > max_sum:
                max_sum = suma_actual
                inicio = i
                fin = j
    return inicio, fin, max_sum

# --- FUNCIÓN PARA MEDIR TIEMPOS ---
def medir_tiempo(n):
    # Generar arreglo aleatorio
    arr = [random.randint(-100, 100) for _ in range(n)]
    arr1 = arr.copy()

    # Medición Divide y Vencerás
    inicio_t1 = time.time()
    max_subarray_divide_conquer(arr, 0, len(arr) - 1)
    fin_t1 = time.time()

    # Medición Fuerza Bruta
    inicio_t2 = time.time()
    max_subarray_bruteforce(arr1)
    fin_t2 = time.time()

    return fin_t1 - inicio_t1, fin_t2 - inicio_t2

if __name__ == "__main__":
    tiempos_dv = []
    tiempos_fb = []
    #--tiempos de ejecucion para diferentes tamanos de entrada solicitados por el profe
    datos = [10, 50, 100, 200, 500, 1000]

    print(f"{'n':<10} | {'D&V (s)':<15} | {'Bruta (s)':<15}")
    print("-" * 45)

    for n in datos:
        t_dv, t_fb = medir_tiempo(n)
        tiempos_dv.append(t_dv)
        tiempos_fb.append(t_fb)
        print(f"{n:<10} | {t_dv:<15.6f} | {t_fb:<15.6f}")
    
    
    plt.figure(figsize=(10, 6))
    sns.set_style("whitegrid")
    
    sns.lineplot(x=datos, y=tiempos_dv, label=r"Divide y Vencerás $O(n \log n)$", marker='o')
    sns.lineplot(x=datos, y=tiempos_fb, label=r"Fuerza Bruta $O(n^2)$", marker='s')
    
    plt.xlabel("Cantidad de datos (N)")
    plt.ylabel("Tiempo de ejecución (s)")
    plt.title("Análisis de Complejidad: Subarreglo Máximo")
    plt.legend()
    
    print("\nMostrando gráfica... (Busca la ventana emergente)")
    plt.show()