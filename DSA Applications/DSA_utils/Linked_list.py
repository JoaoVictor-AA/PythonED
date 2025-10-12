class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Linked_list:
    def __init__(self):
        self.head = None
        self.last = None
        self.pointer = None
        self.size = 0

    def push(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = self.last = new_node
        else:
            self.last.next = new_node
            self.last = new_node
        self.size += 1

    def insert(self, position, value):
        if self.size > 0:
            new_node = Node(value)
            self.pointer = self.head
            if position != 0:
                for x in range(0, position):
                    var = self.pointer.next
                    self.pointer = var
                temp = self.pointer.next
                self.pointer.next = new_node
                new_node.next = temp
                self.size += 1
                self.pointer = None
            else:
                var = self.head
                self.head = new_node
                self.head.next = var
        return "Empty List"

    def print(self):
        looper = self.head
        while looper is not None:
            print(looper.value)
            looper = looper.next

linked = Linked_list()
linked.push(5)
linked.push(3)
linked.insert(3, 10)
linked.push(2)
linked.push(1)
linked.print()

