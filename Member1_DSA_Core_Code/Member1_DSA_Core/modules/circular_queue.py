class CircularQueue:
    """Fixed-capacity circular queue implemented using an array."""

    def __init__(self, capacity):
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Capacity must be a positive integer.")
        self.capacity = capacity
        self.items = [None] * capacity
        self.front_index = -1
        self.rear_index = -1
        self.count = 0

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.capacity

    def enqueue(self, value):
        if self.is_full():
            return False
        if self.is_empty():
            self.front_index = 0
        self.rear_index = (self.rear_index + 1) % self.capacity
        self.items[self.rear_index] = value
        self.count += 1
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        value = self.items[self.front_index]
        self.items[self.front_index] = None
        self.count -= 1
        if self.is_empty():
            self.front_index = -1
            self.rear_index = -1
        else:
            self.front_index = (self.front_index + 1) % self.capacity
        return value

    def front(self):
        return None if self.is_empty() else self.items[self.front_index]

    def rear(self):
        return None if self.is_empty() else self.items[self.rear_index]

    def display(self):
        """Return queue values in FIFO order, not physical array order."""
        result = []
        index = self.front_index
        for _ in range(self.count):
            result.append(self.items[index])
            index = (index + 1) % self.capacity
        return result

    def size(self):
        return self.count

    def clear(self):
        self.items = [None] * self.capacity
        self.front_index = -1
        self.rear_index = -1
        self.count = 0
