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

Selection(lista)
print(lista)