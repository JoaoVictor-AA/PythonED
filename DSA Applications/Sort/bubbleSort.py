from random import shuffle
lista = [x for x in range(1, 11)]
shuffle(lista)
print(f"ANTES: {lista}")


def bubbleSort(lista):
    for x in range(0, len(lista)):
        swap = False
        for y in range(0, len(lista)-1-x):
            if lista[y] > lista[y+1]:
                temp = lista[y+1]
                lista[y+1] = lista[y]
                lista[y] = temp
                swap = True
        if not swap:
            break

bubbleSort(lista)
print(f"DEPOIS: {lista}")


