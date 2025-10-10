from random import shuffle
lista = [x for x in range(1, 11)]
shuffle(lista)
print(lista)
def mergeSort(lista):
    tamanho = len(lista)
    if tamanho <= 1: return lista

    metade = tamanho//2
    lista_esquerda = lista[:metade]
    lista_direita = lista[metade:]

    esquerda = mergeSort(lista_esquerda)
    direita = mergeSort(lista_direita)
    return merge(esquerda, direita)
def merge(lista_direita, lista_esquerda):
    result = []
    i = j = 0
    while i < len(lista_esquerda) and j < len(lista_direita):
        if lista_esquerda[i]<lista_direita[j]:
            result.append(lista_esquerda[i])
            i += 1
        else:
            result.append(lista_direita[j])
            j += 1

    result.extend(lista_esquerda[i:])
    result.extend(lista_direita[j:])
    return result

mergeSort(lista)
print(lista)