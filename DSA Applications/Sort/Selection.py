from random import shuffle
lista = [x for x in range(1, 11)]
shuffle(lista)
print(lista)


def Selection(array: list):
    for x in range(len(array)):
        min_index = x
        for y in range(x+1, len(array)):
            if array[y] < array[min_index]:
                min_index = y
        array[x], array[min_index] = array[min_index], array[x]


def sel(array: list):
    index = -1
    for i in range(len(array)):
        min = index + 1
        for j in range(i, len(array)):
            if array[min] > array[j]:
                min = j
        array[index+1], array[min] = array[min], array[index+1]
        index += 1


sel(lista)
print(lista)