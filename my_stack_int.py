class MyStackInt:

    def __init__(self):
        self._stack = []
        self._max_stack = []

    def push(self, num):
        self._stack.append(num)

        if self._max_stack:
            self._max_stack.append(max(num, self._max_stack[-1]))
        else:
            self._max_stack.append(num)

    def pop(self):
        if not self._stack:
            raise IndexError("Stack is empty")

        self._max_stack.pop()
        return self._stack.pop()

    def max(self):
        if not self._stack:
            raise IndexError("Stack is empty")

        return self._max_stack[-1]


