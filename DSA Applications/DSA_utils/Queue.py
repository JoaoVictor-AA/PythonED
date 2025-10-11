class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def queue(self, value):
        new_node = Node(value)
        if self.size > 0:
            self.tail.next = new_node
            self.tail = new_node
        else:
            self.head = self.tail = new_node
        self.size += 1

    def dequeue(self):
        if self.head:
            value = self.head.value
            new_head = self.head.next
            self.head.value = None
            self.head.next = None
            self.head = new_head
            return value
        return -1

    def peak(self):
        if self.head:
            return self.head.value
        return -1

Fila = Queue()
Fila.queue(2)
Fila.queue(7)
Fila.queue(6)
Fila.dequeue()
print(Fila.peak())

