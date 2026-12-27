import unittest
from modules.linked_list import LinkedList

class TestLinkedList(unittest.TestCase):
    def test_insert_search_delete(self):
        linked = LinkedList()
        linked.insert_at_end(20)
        linked.insert_at_beginning(10)
        linked.insert_at_position(15, 1)
        self.assertEqual(linked.display(), [10, 15, 20])
        self.assertEqual(linked.search(15), 1)
        self.assertEqual(linked.delete_at_position(1), 15)
        self.assertEqual(linked.display(), [10, 20])

    def test_invalid_position(self):
        linked = LinkedList()
        self.assertFalse(linked.insert_at_position(5, 2))
        self.assertEqual(linked.delete_at_position(0), None)

if __name__ == "__main__":
    unittest.main()
