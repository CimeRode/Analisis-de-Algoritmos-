# Algoritmo de ordenamiento por mezcla (merge sort)
def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1 
        else:
            result.append(right[j])
            j = j + 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    # Caso base
    if len(arr) <= 1:
        return arr
    
    # Dividir
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Combinar
    return merge(left, right)


if __name__ == "__main__":
    array = [1,1,1,1,7,6,1,2,6,1]
    print(merge_sort(array))
