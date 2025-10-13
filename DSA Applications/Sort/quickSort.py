def quick_sort(array, low=0, high=None):
    if high is None:
        high = len(array)-1
    if low < high:
        pivot_index = partition(array, low, high)
        quick_sort(array, low, pivot_index-1)
        quick_sort(array, pivot_index+1, high)


def partition(array, low, high):
    pivot = array[high]
    pointer = low - 1
    for i in range(low, high):
        if array[i] < pivot:
            pointer += 1
            array[pointer], array[i] = array[i], array[pointer]

    pointer += 1
    array[high] = array[pointer]
    array[pointer] = pivot
    return pointer


lista = [9, 8, 7, 6, 5, 4, 3, 2, 1]
print(lista)
quick_sort(lista)
print(lista)
