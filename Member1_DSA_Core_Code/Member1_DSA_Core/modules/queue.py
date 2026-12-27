class LinearQueue:
    """A simple FIFO (First In, First Out) linear queue."""

    def __init__(self, capacity=None):
        if capacity is not None and capacity <= 0:
            raise ValueError("Capacity must be a positive number.")
        self.items = []
        self.capacity = capacity

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        return self.capacity is not None and len(self.items) >= self.capacity

    def enqueue(self, value):
        if self.is_full():
            return False
        self.items.append(value)
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)

    def front(self):
        return None if self.is_empty() else self.items[0]

    def rear(self):
        return None if self.is_empty() else self.items[-1]

    def display(self):
        return self.items.copy()

    def size(self):
        return len(self.items)

    def clear(self):
        self.items.clear()
