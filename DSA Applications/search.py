lista = [x for x in range(1, 11)]


def search(array, target):
    low = 0
    high = len(array)
    while low < high:
        half = low + (high - low) // 2
        if array[half] == target:
            return half
        elif array[half] < target:
            low = half + 1
        else:
            high = half
    return -1


print(lista)
print(search(lista, 12))