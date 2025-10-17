from random import shuffle
lista = [x for x in range(1, 11)]
shuffle(lista)
print(lista)


def insertionSort(array: list):
    for i in range(len(array)):
        temp = array[i]
        j = i - 1
        while(j >= 0 and array[j] > temp):
            array[j+1] = array[j]
            j -= 1
        array[j+1] = temp


insertionSort(lista)
print(lista)