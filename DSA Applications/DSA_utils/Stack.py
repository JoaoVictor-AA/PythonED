class Node:
    def __init__(self, valor):
        self.valor = valor
        self.prev = None


class Stack:
    def __init__(self):
        self.top = None
        self.base = None
        self.size = 0

    def add(self, value):
        new_element = Node(value)
        if self.base:
            new_element.prev = self.top
            self.top = new_element
        else:
            self.base = self.top = new_element

    def pop(self):
        if self.base:
            temp_value = self.top.valor
            temp_previous = self.top.prev
            self.top.valor = None
            self.top.prev = None
            self.top = temp_previous
            if not self.top:
                self.base = None
            return temp_value
        return "Empty Stack"

My_stack = Stack()
My_stack.add(5)
My_stack.add(6)
My_stack.add(6)
print(My_stack.pop())
print(My_stack.pop())
print(My_stack.pop())