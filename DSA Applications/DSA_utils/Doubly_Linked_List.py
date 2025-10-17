class Node:
    def __init__(self, data):
        self.data = data
        self.ant = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.first = None
        self.last = None
        self.size = 0

    def append(self, element):
        node = Node(element)
        if self.first is not None:
            self.last.next = node
            node.ant = self.last
            self.last = node
        else:
            self.first = self.last = node
        self.size += 1

    def remove(self):
        if self.last is not None:
            self.last = self.last.ant
            self.last.next = None
            self.size -= 1

    def insert_at(self, element, index):
        node = Node(element)
        searcher = self.first
        if index < self.size:
            for i in range(0, index):
                searcher = searcher.next
            anterior = searcher.ant
            anterior.next = node
            node.ant = anterior
            node.next = searcher
            searcher.ant = node
            self.size += 1

    def print(self):
        runner = self.first
        while runner is not None:
            print(runner.data)
            runner = runner.next


lista = DoublyLinkedList()
lista.append(1)
lista.append(2)
lista.append(3)
lista.append(4)
lista.remove()
lista.print()

