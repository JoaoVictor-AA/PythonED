def quicksort(arr, p, r):
    if p >= r:
        return

    pivot = p
    low = p + 1
    high = r

    while low <= high:
        # avança low até encontrar elemento > pivot
        while low <= r and arr[low] <= arr[pivot]:
            low += 1
        # recua high até encontrar elemento < pivot
        while high >= p and arr[high] > arr[pivot]:
            high -= 1
        # troca se ainda não cruzaram
        if low < high:
            arr[low], arr[high] = arr[high], arr[low]

    # coloca o pivot na posição correta
    if arr[pivot] > arr[high]:
        arr[pivot], arr[high] = arr[high], arr[pivot]

    # recursão nas partições
    quicksort(arr, p, high - 1)
    quicksort(arr, high + 1, r)


# 🔎 Exemplo para teste de mesa
arr = [12, 4, 5, 6, 7, 3, 1, 15]
print("Antes:", arr)
quicksort(arr, 0, len(arr) - 1)
print("Depois:", arr)
