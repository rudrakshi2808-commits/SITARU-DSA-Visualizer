class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list with zero-based positions."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self._size += 1
        return True

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1
        return True

    def insert_at_position(self, data, position):
        if not isinstance(position, int) or position < 0 or position > self._size:
            return False
        if position == 0:
            return self.insert_at_beginning(data)
        new_node = Node(data)
        current = self.head
        for _ in range(position - 1):
            current = current.next
        new_node.next = current.next
        current.next = new_node
        self._size += 1
        return True

    def delete_by_value(self, value):
        if self.head is None:
            return False
        if self.head.data == value:
            self.head = self.head.next
            self._size -= 1
            return True
        current = self.head
        while current.next is not None:
            if current.next.data == value:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def delete_at_position(self, position):
        if not isinstance(position, int) or position < 0 or position >= self._size:
            return None
        if position == 0:
            value = self.head.data
            self.head = self.head.next
            self._size -= 1
            return value
        current = self.head
        for _ in range(position - 1):
            current = current.next
        value = current.next.data
        current.next = current.next.next
        self._size -= 1
        return value

    def search(self, value):
        current = self.head
        index = 0
        while current is not None:
            if current.data == value:
                return index
            current = current.next
            index += 1
        return -1

    def display(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.data)
            current = current.next
        return values

    def clear(self):
        self.head = None
        self._size = 0
