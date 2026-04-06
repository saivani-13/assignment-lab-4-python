class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.items:
            return self.items.pop()
        return "Stack is empty"

    def peek(self):
        if self.items:
            return self.items[-1]
        return "Stack is empty"

    def size(self):
        return len(self.items)


# Example
s = Stack()
s.push(10)
s.push(20)
print(s.pop())
print(s.peek())
print(s.size())