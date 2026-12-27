class Stack:
    """A simple stack that follows LIFO (Last In, First Out)."""

    def __init__(self, capacity=None):
        if capacity is not None and capacity <= 0:
            raise ValueError("Capacity must be a positive number.")
        self.items = []
        self.capacity = capacity

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        return self.capacity is not None and len(self.items) >= self.capacity

    def push(self, value):
        if self.is_full():
            return False
        self.items.append(value)
        return True

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def display(self):
        """Return elements from bottom to top."""
        return self.items.copy()

    def size(self):
        return len(self.items)

    def clear(self):
        self.items.clear()
