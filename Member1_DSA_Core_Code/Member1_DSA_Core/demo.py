"""Small console demo for Member 1's modules."""

from modules.stack import Stack
from modules.queue import LinearQueue
from modules.circular_queue import CircularQueue
from modules.linked_list import LinkedList
from modules.binary_search_tree import BinarySearchTree
from algorithms.linear_search import linear_search
from algorithms.binary_search import binary_search
from algorithms.bubble_sort import bubble_sort


def main():
    print("=== MEMBER 1: DSA CORE DEMO ===")

    stack = Stack()
    stack.push(10)
    stack.push(20)
    print("\\nStack:", stack.display(), "| pop:", stack.pop())

    queue = LinearQueue()
    queue.enqueue(10)
    queue.enqueue(20)
    print("Linear Queue:", queue.display(), "| dequeue:", queue.dequeue())

    circular = CircularQueue(3)
    for item in (1, 2, 3):
        circular.enqueue(item)
    circular.dequeue()
    circular.enqueue(4)
    print("Circular Queue:", circular.display())

    linked = LinkedList()
    linked.insert_at_end(10)
    linked.insert_at_end(20)
    linked.insert_at_beginning(5)
    print("Linked List:", linked.display(), "| position of 20:", linked.search(20))

    tree = BinarySearchTree()
    for item in (50, 30, 70, 20, 40, 60, 80):
        tree.insert(item)
    print("BST inorder:", tree.inorder())
    print("BST preorder:", tree.preorder())
    print("BST postorder:", tree.postorder())

    numbers = [7, 2, 9, 1, 5]
    print("\\nLinear search for 9:", linear_search(numbers, 9))
    sorted_numbers = bubble_sort(numbers)
    print("Bubble sort:", sorted_numbers)
    print("Binary search for 5:", binary_search(sorted_numbers, 5))


if __name__ == "__main__":
    main()
