class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Linked_list:
    def __init__(self):
        self.head = None
        self.last = None
        self.size = 0

    def add_new_value(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
        else:
            self.head.next = new_node
            self.last = new_node
        self.size += 1


    def print(self):
        for x in range(self.size):
            print(f"{self.head.value}")
